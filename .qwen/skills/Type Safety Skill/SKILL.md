# Cross-Stack Type Safety Skill

## Purpose
Maintain type consistency between TypeScript and Python

## Implementation

### 1. Define shared TypeScript/Python interfaces
- Create common data schemas that work for both frontend and backend
- Use tools like json-schema or OpenAPI to define shared types
- Establish naming conventions that work across both languages

### 2. Create API request/response type definitions
- Define strict interfaces for all API endpoints
- Ensure bidirectional type checking between client and server
- Document expected data structures with examples

### 3. Implement runtime validation with Pydantic
- Use Pydantic models to validate incoming requests in Python
- Generate TypeScript types from Python models when possible
- Handle type mismatches gracefully with clear error messages

### 4. Ensure frontend-backend type alignment
- Implement CI/CD checks to validate type consistency
- Use tools that can generate TypeScript types from Python models
- Establish protocols for updating types when APIs evolve