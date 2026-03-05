import requests
from .models import Agent
import uuid

def route_task(capability, input_text):
    """
    Finds an agent with the requested capability,
    sends A2A task, and returns response.
    """
    # Find first active agent with this capability
    agent = Agent.objects.filter(
        capabilities__contains=[capability],
        status="active"
    ).first()

    if not agent:
        return {
            "task_id": str(uuid.uuid4()),
            "status": "error",
            "result": None,
            "error": f"No active agent found for capability '{capability}'"
        }

    payload = {
        "task_id": str(uuid.uuid4()),
        "capability": capability,
        "input": input_text,
        "context": {}
    }

    try:
        response = requests.post(agent.endpoint_url, json=payload)
        return response.json()
    except Exception as e:
        return {
            "task_id": payload["task_id"],
            "status": "error",
            "result": None,
            "error": str(e)
        }