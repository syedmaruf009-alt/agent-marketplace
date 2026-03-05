import os
import openai
import requests
from dotenv import load_dotenv
from flask import Flask, request, jsonify

# Load environment variables
load_dotenv()

# Set OpenAI API key
openai.api_key = os.getenv("AZURE_OPENAI_KEY")
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2023-05-15"

MODEL_NAME = os.getenv("AZURE_OPENAI_MODEL")  # e.g., "gpt-3.5-turbo"
REGISTRY_URL = os.getenv("REGISTRY_URL", "http://localhost:8000/api/agents/register")
AGENT_URL = os.getenv("MATH_AGENT_URL", "http://localhost:8001/execute")

app = Flask(__name__)


def register_with_registry():
    payload = {
        "name": "Math Agent",
        "description": "Solves and explains math problems.",
        "capabilities": ["math", "calculation"],
        "endpoint_url": AGENT_URL,
        "status": "active",
    }
    try:
        requests.post(REGISTRY_URL, json=payload, timeout=10)
    except requests.RequestException as exc:
        print(f"Agent registration failed: {exc}")

@app.route("/execute", methods=["POST"])
def execute():
    data = request.json
    task_id = data["task_id"]
    question = data["input"]

    try:
        # Using OpenAI SDK v0.28 interface to make requests
        response = openai.ChatCompletion.create(
            model=MODEL_NAME,  # Use your model from Azure
            messages=[
                {"role": "system", "content": "You are a helpful math assistant."},
                {"role": "user", "content": question}
            ],
            temperature=0
        )

        # Return response
        answer = response['choices'][0]['message']['content'].strip()

        return jsonify({
            "task_id": task_id,
            "status": "success",
            "result": answer,
            "error": None
        })
    except Exception as e:
        return jsonify({
            "task_id": task_id,
            "status": "error",
            "result": None,
            "error": str(e)
        })

if __name__ == "__main__":
    register_with_registry()
    app.run(port=8001)
