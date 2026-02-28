from pydantic import BaseModel
from datetime import datetime

# Request model
class AgentLogCreate(BaseModel):
    agent_name: str
    action: str
    timestamp: datetime

    class Config:
        from_attributes = True  # For SQLAlchemy V2 (replaces orm_mode)

# Response model
class AgentLogResponse(BaseModel):
    id: int
    agent_name: str
    action: str
    timestamp: datetime

    model_config = {
    "from_attributes": True
}