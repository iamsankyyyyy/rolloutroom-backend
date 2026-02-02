from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.crud import agent_logs as agent_crud
from app.schemas.agent_log import AgentLogCreate, AgentLogResponse
from app.database.session import get_db
from typing import List

from app.core.dependencies import get_current_user
from app.models.user import User

@router.post("/")
def create_project_endpoint(project: ProjectCreate, owner_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Only authenticated users can access
    return project_crud.create_project(db, project, owner_id)

router = APIRouter(prefix="/agent_logs", tags=["agent_logs"])

@router.post("/", response_model=AgentLogResponse, status_code=status.HTTP_201_CREATED)
def create_agent_log_endpoint(log: AgentLogCreate, db: Session = Depends(get_db)):
    """
    Create a new AI agent log entry.
    """
    return agent_log_crud.create_agent_log(db, log)

@router.get("/", response_model=List[AgentLogResponse])
def list_agent_logs(db: Session = Depends(get_db)):
    """
    Retrieve all AI agent logs.
    """
    return agent_log_crud.get_agent_logs(db)

@router.get("/{log_id}", response_model=AgentLogResponse)
def get_agent_log_endpoint(log_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific AI agent log by ID.
    """
    log = agent_log_crud.get_agent_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Agent log not found")
    return log

@router.delete("/{log_id}", response_model=AgentLogResponse)
def delete_agent_log_endpoint(log_id: int, db: Session = Depends(get_db)):
    """
    Delete an AI agent log by ID.
    """
    log = agent_log_crud.delete_agent_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Agent log not found")
    return log