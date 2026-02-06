# JWT Authentication Bridge Skill

## Purpose
Seamlessly connect Better Auth (TypeScript) with FastAPI (Python) to create a unified authentication system across the full stack.

## Implementation

### 1. Configure Better Auth JWT Plugin in Next.js

Set up Better Auth with JWT configuration:

```typescript
// lib/better-auth.ts
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";

const auth = betterAuth({
  // your auth configuration
  plugins: [
    jwt({
      secret: process.env.JWT_SECRET || "your-secret-key",
      expiresIn: "1h",
      algorithm: "HS256"
    })
  ]
});

export default auth;
```

Configure the JWT plugin to generate tokens compatible with FastAPI:

```typescript
// lib/jwt-config.ts
import { encode, decode } from "jose";

export const createToken = async (payload: any) => {
  const secret = new TextEncoder().encode(process.env.JWT_SECRET);
  return await new jose.SignJWT(payload)
    .setProtectedHeader({ alg: "HS256" })
    .setIssuedAt()
    .setExpirationTime("1h")
    .sign(secret);
};

export const verifyToken = async (token: string) => {
  const secret = new TextEncoder().encode(process.env.JWT_SECRET);
  try {
    const verified = await jose.jwtVerify(token, secret);
    return verified.payload;
  } catch (error) {
    return null;
  }
};
```

### 2. Create Python JWT Verification in FastAPI

Implement JWT verification in FastAPI using PyJWT:

```python
# api/auth/jwt_handler.py
from datetime import datetime, timedelta
from typing import Optional
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

# Configuration
JWT_SECRET = "your-secret-key"  # Should match the one in Next.js
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

security = HTTPBearer()

class TokenData(BaseModel):
    user_id: Optional[str] = None

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return encoded_jwt

def verify_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return None

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user_id: str = payload.get("user_id")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token_data = TokenData(user_id=user_id)
    return token_data
```

### 3. Implement Token Refresh Mechanism

Create a token refresh system that works across both stacks:

```typescript
// lib/token-refresh.ts
import { verifyToken } from './jwt-config';

export const refreshTokenIfNeeded = async (currentToken: string) => {
  const decoded = await verifyToken(currentToken);
  
  if (!decoded) {
    throw new Error('Invalid token');
  }

  // Check if token expires in the next 5 minutes
  const now = Math.floor(Date.now() / 1000);
  const fiveMinutesFromNow = now + 300; // 5 minutes in seconds
  
  if (decoded.exp && decoded.exp < fiveMinutesFromNow) {
    // Token is expiring soon, refresh it
    try {
      const response = await fetch('/api/auth/refresh', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${currentToken}`
        }
      });
      
      if (response.ok) {
        const { newToken } = await response.json();
        // Update the token in local storage or wherever you store it
        localStorage.setItem('auth-token', newToken);
        return newToken;
      } else {
        // Refresh failed, redirect to login
        window.location.href = '/login';
        return null;
      }
    } catch (error) {
      console.error('Token refresh failed:', error);
      return null;
    }
  }
  
  // Token is still valid, return as is
  return currentToken;
};
```

And the corresponding FastAPI endpoint:

```python
# api/auth/endpoints.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

router = APIRouter()
security = HTTPBearer()

@router.post("/refresh")
async def refresh_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    
    # Verify the current token
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    # Create a new token with extended expiration
    new_token = create_access_token(
        data={"user_id": payload.get("user_id")},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return {"newToken": new_token}
```

### 4. Handle Cross-Stack Authentication Flow

Implement middleware to ensure consistent authentication flow:

```typescript
// lib/api-client.ts
import { refreshTokenIfNeeded } from './token-refresh';

class ApiClient {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  async request(endpoint: string, options: RequestInit = {}) {
    let token = localStorage.getItem('auth-token');
    
    if (token) {
      // Refresh token if needed
      const refreshedToken = await refreshTokenIfNeeded(token);
      if (!refreshedToken) {
        throw new Error('Authentication required');
      }
      token = refreshedToken;
      
      // Add token to request headers
      options.headers = {
        ...options.headers,
        'Authorization': `Bearer ${token}`
      };
    }

    const response = await fetch(`${this.baseUrl}${endpoint}`, options);

    if (response.status === 401) {
      // Token might be invalid, redirect to login
      window.location.href = '/login';
      return;
    }

    return response;
  }
}

export const apiClient = new ApiClient(process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000');
```

```python
# api/middleware/auth_middleware.py
from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse

async def auth_middleware(request: Request, call_next):
    # Extract token from header
    auth_header = request.headers.get("authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        
        # Verify the token
        payload = verify_token(token)
        if payload:
            # Add user info to request state
            request.state.user = payload
        else:
            # Invalid token
            if request.url.path.startswith("/api"):
                return JSONResponse(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    content={"detail": "Invalid authentication credentials"}
                )
            else:
                # For non-API routes, you might want to redirect
                pass
    
    response = await call_next(request)
    return response
```

## Integration Tips

1. Ensure both stacks use the same JWT secret and algorithm
2. Match token expiration times between stacks
3. Implement consistent error handling for authentication failures
4. Use HTTPS in production to protect tokens in transit
5. Store tokens securely (preferably in httpOnly cookies for sensitive operations)
6. Implement proper logout functionality that clears tokens from both client and server

## Security Considerations

- Use strong, randomly generated secrets for JWT signing
- Implement proper token revocation mechanisms
- Consider using refresh tokens for long-lived sessions
- Validate token claims on both client and server
- Implement rate limiting for authentication endpoints