from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone
import uuid

class SessionBase(SQLModel):
    user_id: str
    token: str = Field(unique=True)
    expires_at: datetime

class Session(SessionBase, table=True):
    id: Optional[str] = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    user_id: str = Field(foreign_key="user.id")  # Foreign key to the user table
    token: str = Field(unique=True, nullable=False)
    expires_at: datetime
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    last_accessed: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    device_info: Optional[str] = None
    ip_address: Optional[str] = None

class SessionCreate(SessionBase):
    pass

class SessionRead(SessionBase):
    id: str
    created_at: datetime
    last_accessed: datetime
    device_info: Optional[str] = None
    ip_address: Optional[str] = None