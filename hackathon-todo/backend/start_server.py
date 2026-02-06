from src.main import app
from src.database_init import create_db_and_tables
import uvicorn
import os

if __name__ == "__main__":
    # Create database tables
    create_db_and_tables()
    
    # Get host and port from environment variables or use defaults
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    # Start the server
    uvicorn.run(app, host=host, port=port)