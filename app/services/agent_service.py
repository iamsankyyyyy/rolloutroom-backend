from openai import OpenAI
from sqlalchemy.orm import Session

from app.core.config import settings
from app.crud import agent_logs as agent_log_crud
from app.schemas.agent_log import AgentLogCreate

# Initialize OpenAI client using centralized settings
client = OpenAI(api_key=settings.OPENAI_API_KEY)


def execute_agent_action(db: Session, agent_name: str, action: str, payload: str):
    """
    Executes the AI agent task using GPT and logs input/output in the database.
    
    Args:
        db (Session): SQLAlchemy DB session
        agent_name (str): Name of the AI agent
        action (str): Task or instruction for the agent
        payload (str): Input data for the task
    
    Returns:
        dict: Contains agent name, action, and GPT output or error message
    """
    try:
        # Call OpenAI GPT API
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # you can switch to any model you have access to
            messages=[
                {"role": "system", "content": f"You are an AI agent named {agent_name}."},
                {"role": "user", "content": f"Perform action: {action} with payload: {payload}"}
            ],
            max_tokens=500
        )

        ai_output = response.choices[0].message.content.strip()

        # Log input/output in database
        log_entry = AgentLogCreate(
            agent_name=agent_name,
            action=action,
            input_payload=payload,
            output_result=ai_output
        )
        agent_log_crud.create_agent_log(db, log_entry)

        return {"agent_name": agent_name, "action": action, "output": ai_output}

    except Exception as e:
        # Log errors to DB for auditing
        log_entry = AgentLogCreate(
            agent_name=agent_name,
            action=action,
            input_payload=payload,
            output_result=f"Error: {str(e)}"
        )
        agent_log_crud.create_agent_log(db, log_entry)
        return {"error": str(e)}