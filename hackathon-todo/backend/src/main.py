from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, tasks
import os

app = FastAPI(title="Todo Application API", version="1.0.0")

# CORS configuration
origins = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3001",
]

if os.getenv("ENVIRONMENT") == "production":
    origins.append("https://yourdomain.com")  # Add your production domain

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Uncomment the following line if you need to allow credentials in production
    # expose_headers=["Access-Control-Allow-Origin"]
)

# Include API routes
app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo Application API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}