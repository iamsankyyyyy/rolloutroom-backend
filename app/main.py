from fastapi import FastAPI

from app.api.routes.user import router as user_router
from app.api.routes.project import router as project_router
from app.api.routes.task import router as task_router
from app.api.routes.agent import router as agent_router
from app.api.routes.agent_log import router as agent_log_router

app = FastAPI(
    title="AI Multi-Agent Workflow Assistant Backend",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)
app.include_router(agent_router)
app.include_router(agent_log_router)

@app.get("/")
def root():
    return {"message": "Backend is running successfully"}