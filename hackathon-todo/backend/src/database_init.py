from sqlmodel import SQLModel, create_engine
from .models.user import User
from .models.session import Session
from .models.task import Task
from .database import DATABASE_URL

# Create the engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()