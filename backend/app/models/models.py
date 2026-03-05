from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, JSON
from datetime import datetime
from app.core.database import Base

class Agent(Base):
    __tablename__ = "agents"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    status = Column(String(20), default="idle")  # idle, running, error, stopped
    cpu_usage = Column(Float, default=0.0)
    memory_usage = Column(Float, default=0.0)
    tasks_completed = Column(Integer, default=0)
    tasks_failed = Column(Integer, default=0)
    last_heartbeat = Column(DateTime)
    config = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer)
    name = Column(String(200), nullable=False)
    status = Column(String(20), default="pending")  # pending, running, completed, failed
    progress = Column(Float, default=0.0)
    result = Column(JSON)
    error = Column(String(500))
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

class Metric(Base):
    __tablename__ = "metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer)
    metric_type = Column(String(50))  # cpu, memory, task_duration, api_latency
    value = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)
