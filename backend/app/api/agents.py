from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime

from app.core.database import get_db
from app.models.models import Agent

router = APIRouter()

class AgentCreate(BaseModel):
    name: str
    config: dict = {}

class AgentResponse(BaseModel):
    id: int
    name: str
    status: str
    cpu_usage: float
    memory_usage: float
    tasks_completed: int
    tasks_failed: int
    last_heartbeat: datetime | None = None
    created_at: datetime
    
    class Config:
        from_attributes = True

@router.post("/", response_model=AgentResponse)
async def create_agent(agent: AgentCreate, db: Session = Depends(get_db)):
    db_agent = Agent(name=agent.name, config=agent.config)
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    return db_agent

@router.get("/", response_model=List[AgentResponse])
async def list_agents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Agent).offset(skip).limit(limit).all()

@router.get("/{agent_id}", response_model=AgentResponse)
async def get_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

@router.put("/{agent_id}/status")
async def update_status(agent_id: int, status: str, cpu: float = 0, memory: float = 0, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    agent.status = status
    agent.cpu_usage = cpu
    agent.memory_usage = memory
    agent.last_heartbeat = datetime.utcnow()
    db.commit()
    return {"status": "updated", "agent_id": agent_id}

@router.delete("/{agent_id}")
async def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    db.delete(agent)
    db.commit()
    return {"status": "deleted", "agent_id": agent_id}
