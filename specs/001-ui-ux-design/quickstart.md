# Quickstart Guide: Todo Application

## Overview
This guide provides step-by-step instructions to set up and run the Todo application with authentication and custom UI.

## Prerequisites
- Node.js 18+ with npm
- Python 3.11+
- PostgreSQL (or access to Neon PostgreSQL)
- Git

## Environment Setup

### 1. Clone the Repository
```bash
git clone [repository-url]
cd hackathon-todo
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Edit .env with your configuration
# Set DATABASE_URL to your Neon PostgreSQL URL
# Set BETTER_AUTH_SECRET to a secure random string
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory (from project root)
cd ../frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local

# Edit .env.local with your configuration
# Set NEXT_PUBLIC_API_URL to your backend URL (e.g., http://localhost:8000)
# Set BETTER_AUTH_SECRET to match the backend
# Set BETTER_AUTH_URL to your frontend URL (e.g., http://localhost:3000)
```

## Configuration

### Backend Configuration (.env)
```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-change-in-production
JWT_ALGORITHM=HS256
ENVIRONMENT=development
HOST=0.0.0.0
PORT=8000
```

### Frontend Configuration (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-super-secret-jwt-key-change-in-production
BETTER_AUTH_URL=http://localhost:3000
NODE_ENV=development
```

## Running the Application

### 1. Start the Backend
```bash
# From the backend directory
cd backend

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run the backend server
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Start the Frontend
```bash
# From the frontend directory
cd frontend

# Run the development server
npm run dev
```

### 3. Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend API Docs: http://localhost:8000/docs

## Database Setup

### Initialize Database Tables
```bash
# From the backend directory
cd backend

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Run database initialization
python -c "from src.database_init import create_db_and_tables; create_db_and_tables()"
```

## Key Features Walkthrough

### 1. Authentication Flow
1. Visit http://localhost:3000 (Welcome page)
2. Click "Get Started" to go to registration
3. Register with name, email, and password
4. Automatically logged in and redirected to dashboard
5. Or use "Already have account? Login" to sign in

### 2. Task Management
1. On the dashboard, click "Add Task" to create a new task
2. Fill in title, description, priority, and due date
3. View tasks in different status tabs (In Process, Pending, Completed, All)
4. Update task status using action buttons
5. Edit or delete tasks as needed

### 3. Responsive Design
- The application works on mobile, tablet, and desktop
- On mobile, the sidebar collapses to a hamburger menu
- All animations and interactions work across devices

## API Endpoints

### Authentication
- `POST /api/auth/register` - Create new user
- `POST /api/auth/login` - Authenticate user
- `POST /api/auth/logout` - Log out user

### Tasks
- `GET /api/tasks` - Get user's tasks
- `POST /api/tasks` - Create new task
- `GET /api/tasks/{id}` - Get specific task
- `PUT /api/tasks/{id}` - Update task
- `PATCH /api/tasks/{id}/complete` - Toggle completion
- `DELETE /api/tasks/{id}` - Delete task

## Troubleshooting

### Common Issues

#### Backend won't start
- Ensure virtual environment is activated
- Check that all dependencies are installed
- Verify environment variables are set correctly

#### Frontend can't connect to backend
- Ensure backend is running on the specified port
- Check that NEXT_PUBLIC_API_URL is set correctly
- Verify CORS settings if running on different ports

#### Database connection errors
- Verify DATABASE_URL is correct
- Ensure PostgreSQL server is running
- Check that SSL settings match your database provider

#### Authentication not working
- Ensure BETTER_AUTH_SECRET is identical in both frontend and backend
- Check that JWT tokens are being properly sent with requests
- Verify that the database has the correct user tables

## Development Commands

### Backend
```bash
# Run tests
python -m pytest

# Format code
black .

# Check types
mypy .
```

### Frontend
```bash
# Run tests
npm test

# Build for production
npm run build

# Format code
npm run format

# Check types
npm run type-check
```

## Production Deployment

### Building for Production
```bash
# Frontend
cd frontend
npm run build

# Backend
cd backend
# Ensure production environment variables are set
```

### Environment Variables for Production
- Set NODE_ENV=production for frontend
- Set ENVIRONMENT=production for backend
- Use secure, randomly generated secrets
- Ensure SSL certificates are configured