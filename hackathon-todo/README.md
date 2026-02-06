# Hackathon Todo Application

A full-stack todo application with authentication, task management, and responsive UI.

## Tech Stack

- **Frontend**: Next.js 16+, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python 3.9+
- **Database**: Neon PostgreSQL with SQLModel
- **Authentication**: Better Auth with JWT

## Setup Instructions

### Prerequisites

- Node.js 18+
- Python 3.9+
- Poetry or pip for Python dependency management
- pnpm or npm for JavaScript dependency management

### Environment Variables

Create `.env` files in both frontend and backend directories with the required configuration.

### Frontend Setup

```bash
cd frontend
pnpm install
pnpm dev
```

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn src.main:app --reload
```

## Project Structure

```
hackathon-todo/
├── frontend/                 # Next.js application
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API clients and auth services
│   │   ├── styles/           # Global styles and theme
│   │   └── utils/            # Utility functions
│   ├── public/
│   └── package.json
├── backend/                  # FastAPI application
│   ├── src/
│   │   ├── models/           # SQLModel database models
│   │   ├── services/         # Business logic
│   │   ├── api/              # API route handlers
│   │   └── auth/             # Authentication utilities
│   ├── tests/
│   └── requirements.txt
└── README.md
```

## Features

- User authentication (registration, login, logout)
- Task management (create, read, update, delete)
- Task status tracking (pending, in process, completed)
- Task priority levels (high, medium, low)
- Responsive design for mobile, tablet, and desktop
- Purple-pink gradient theme
- Smooth animations and transitions