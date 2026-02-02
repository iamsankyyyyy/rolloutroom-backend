from fastapi import FastAPI
from app.api.routes import users, projects, tasks, agents, agent_logs

app = FastAPI(
    title="AI Multi-Agent Workflow Assistant Backend",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(projects.router)
app.include_router(tasks.router)
app.include_router(agents.router)
app.include_router(agent_logs.router)

@app.get("/")
def root():
    return {"message": "Backend is running successfully"}