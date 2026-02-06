from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import Session, select, func
from typing import List, Optional
from ..database import get_session
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User
from ..auth.middleware import verify_token
from datetime import datetime

router = APIRouter(tags=["Tasks"])

@router.get("/tasks", response_model=List[Task])
def get_tasks(
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session),
    status_param: Optional[str] = Query(None, alias="status"),
    priority: Optional[str] = Query(None),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0)
):
    # Build query with user isolation
    query = select(Task).where(Task.user_id == current_user.id)
    
    # Apply filters if provided
    if status_param:
        query = query.where(Task.status == status_param)
    if priority:
        query = query.where(Task.priority == priority)
    
    # Apply pagination
    query = query.offset(offset).limit(limit)
    
    tasks = session.exec(query).all()
    return tasks


@router.post("/tasks", response_model=Task)
def create_task(
    task: TaskCreate,
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session)
):
    # Create new task
    db_task = Task(
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        due_date=task.due_date,
        user_id=current_user.id
    )
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


@router.get("/tasks/{task_id}", response_model=Task)
def get_task(
    task_id: str,
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session)
):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this task")
    return task


@router.put("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: str,
    task_update: TaskUpdate,
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session)
):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this task")
    
    # Update task with provided values
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: str,
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session)
):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this task")
    
    session.delete(task)
    session.commit()
    return {"message": "Task deleted successfully"}


@router.patch("/tasks/{task_id}/complete")
def toggle_complete(
    task_id: str,
    current_user: User = Depends(verify_token),
    session: Session = Depends(get_session)
):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to modify this task")
    
    # Toggle completion status
    from datetime import datetime
    task.completed_at = datetime.utcnow() if not task.completed_at else None
    task.status = "completed" if not task.completed_at else "pending"
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task