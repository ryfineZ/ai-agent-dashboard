from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from app.core.database import get_db
from app.models.models import Task

router = APIRouter()

class TaskCreate(BaseModel):
    agent_id: int
    name: str

class TaskResponse(BaseModel):
    id: int
    agent_id: int
    name: str
    status: str
    progress: float
    result: dict | None = None
    error: str | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.post("/", response_model=TaskResponse)
async def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(agent_id=task.agent_id, name=task.name)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.get("/", response_model=List[TaskResponse])
async def list_tasks(agent_id: Optional[int] = None, status: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Task)
    if agent_id:
        query = query.filter(Task.agent_id == agent_id)
    if status:
        query = query.filter(Task.status == status)
    return query.order_by(Task.created_at.desc()).limit(100).all()

@router.put("/{task_id}/progress")
async def update_progress(task_id: int, progress: float, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.progress = progress
    if progress >= 100:
        task.status = "completed"
        task.completed_at = datetime.utcnow()
    db.commit()
    return {"status": "updated", "task_id": task_id, "progress": progress}
