# Todo Application - Setup Instructions

This document explains how to set up and run the Todo application with proper authentication and database integration.

## Backend Setup

1. Navigate to the backend directory:
   ```
   cd hackathon-todo/backend
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows: `venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Copy the example environment file:
   ```
   cp .env.example .env
   ```
   
   Then edit the `.env` file with your specific configuration.

6. Start the backend server:
   - On Windows: `start_server.bat`
   - On macOS/Linux: `python start_server.py`

## Frontend Setup

1. Navigate to the frontend directory:
   ```
   cd hackathon-todo/frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Copy the example environment file:
   ```
   cp .env.example .env
   ```
   
   Then edit the `.env` file with your specific configuration.

4. Start the frontend development server:
   - On Windows: `start_dev.bat`
   - On macOS/Linux: `npm run dev`

## Environment Variables

### Backend (.env)
- `DATABASE_URL`: Database connection string (default: SQLite)
- `BETTER_AUTH_SECRET`: Secret key for JWT tokens
- `JWT_ALGORITHM`: Algorithm for JWT (default: HS256)
- `ENVIRONMENT`: Environment (development/production)
- `HOST`: Host to bind to (default: 0.0.0.0)
- `PORT`: Port to run the server on (default: 8000)

### Frontend (.env)
- `NEXT_PUBLIC_API_URL`: Backend API URL (default: http://localhost:8000)
- `NODE_ENV`: Environment (development/production)

## Important Notes

- Make sure both backend and frontend are running simultaneously
- The backend serves API endpoints at `/api/*`
- The frontend expects the backend to be available at the URL specified in `NEXT_PUBLIC_API_URL`
- Authentication tokens are stored in browser's localStorage