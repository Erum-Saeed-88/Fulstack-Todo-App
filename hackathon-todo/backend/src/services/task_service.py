from sqlmodel import Session, select
from typing import List, Optional
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User

def create_task(session: Session, task: TaskCreate, user_id: str) -> Task:
    db_task = Task.from_orm(task)
    db_task.user_id = user_id
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

def get_tasks_by_user(
    session: Session, 
    user_id: str, 
    status: Optional[str] = None, 
    priority: Optional[str] = None
) -> List[Task]:
    query = select(Task).where(Task.user_id == user_id)
    
    if status:
        query = query.where(Task.status == status)
    if priority:
        query = query.where(Task.priority == priority)
    
    return session.exec(query).all()

def get_task_by_id_and_user(session: Session, task_id: str, user_id: str) -> Optional[Task]:
    query = select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
    return session.exec(query).first()

def update_task(session: Session, task_id: str, task_update: TaskUpdate, user_id: str) -> Optional[Task]:
    db_task = get_task_by_id_and_user(session, task_id, user_id)
    if not db_task:
        return None
    
    # Update task with provided values
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

def delete_task(session: Session, task_id: str, user_id: str) -> bool:
    db_task = get_task_by_id_and_user(session, task_id, user_id)
    if not db_task:
        return False
    
    session.delete(db_task)
    session.commit()
    return True

def toggle_task_completion(session: Session, task_id: str, user_id: str) -> Optional[Task]:
    db_task = get_task_by_id_and_user(session, task_id, user_id)
    if not db_task:
        return None
    
    # Toggle completion status
    from datetime import datetime
    db_task.completed_at = datetime.utcnow() if not db_task.completed_at else None
    db_task.status = "completed" if not db_task.completed_at else "pending"
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task