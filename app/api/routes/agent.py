from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.agent_log import AgentLogCreate, AgentLogResponse
from app.crud import agent_logs as agent_log_crud
from app.database.deps import get_db
from app.services.agent_service import AIAgentService

from app.core.dependencies import get_current_user
from app.models.user import User

@router.post("/")
def create_project_endpoint(project: ProjectCreate, owner_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Only authenticated users can access
    return project_crud.create_project(db, project, owner_id)
    
router = APIRouter(prefix="/logs", tags=["AgentLogs"])

@router.post("/", response_model=AgentLogResponse)
def create_log(log: AgentLogCreate, db: Session = Depends(get_db)):
    return agent_log_crud.create_agent_log(db, log)

@router.get("/", response_model=list[AgentLogResponse])
def read_logs(db: Session = Depends(get_db)):
    return agent_log_crud.get_agent_logs(db)

@router.get("/{log_id}", response_model=AgentLogResponse)
def read_log(log_id: int, db: Session = Depends(get_db)):
    log = agent_log_crud.get_agent_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return log

@router.get("/task/{task_id}", response_model=list[AgentLogResponse])
def read_task_logs(task_id: int, db: Session = Depends(get_db)):
    return agent_log_crud.get_task_logs(db, task_id)

@router.post("/execute")
def execute_agent(agent_name: str, action: str, payload: dict, db: Session = Depends(get_db)):
    agent_service = AIAgentService(db)
    result = agent_service.handle_task(agent_name, action, payload)
    return result

@router.delete("/{log_id}")
def remove_log(log_id: int, db: Session = Depends(get_db)):
    log = agent_log_crud.delete_agent_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Log not found")
    return {"message": "Log deleted"}