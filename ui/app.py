import streamlit as st
import requests
import os
from dotenv import load_dotenv
from pathlib import Path

# Ensure the path to the .env file is correct
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)  # Load the environment variables from the .env file

# Check if the API Key is loaded
api_key = os.getenv("AZURE_OPENAI_KEY")

# Optional: debug print to confirm Streamlit sees the variables
if api_key:
    st.success("API Key loaded successfully!")
else:
    st.error("❌ API Key is not loaded!")

# Display loaded environment variables (for debugging)
st.write("Key loaded:", api_key[:5] if api_key else "None")
st.write("AZURE_OPENAI_ENDPOINT:", os.getenv("AZURE_OPENAI_ENDPOINT"))
st.write("AZURE_OPENAI_MODEL:", os.getenv("AZURE_OPENAI_MODEL"))

st.set_page_config(page_title="Agent Marketplace", layout="wide")
st.title("Agent Marketplace")

# --------- TAB 1: Agent Directory ---------
tab1, tab2 = st.tabs(["Agent Directory", "Send Task"])

with tab1:
    try:
        res = requests.get("http://localhost:8000/api/agents/list")
        agents = res.json()
        st.write(f"Total agents: {len(agents)}")
        for a in agents:
            st.subheader(a["name"])
            st.write("Description:", a["description"])
            st.write("Capabilities:", ", ".join(a["capabilities"]))
            st.write("Endpoint:", a["endpoint_url"])
            st.write("Status:", a["status"])
            st.write("---")
    except Exception as e:
        st.error(f"Failed to fetch agents: {e}")

# --------- TAB 2: Send Task ---------
with tab2:
    try:
        # Get capabilities dynamically
        res = requests.get("http://localhost:8000/api/agents/list")
        agents = res.json()
        capabilities = []
        for a in agents:
            capabilities.extend(a["capabilities"])
        capabilities = list(set(capabilities))

        agent_cap = st.selectbox("Select Capability", capabilities)
        task_input = st.text_area("Enter Task Input")

        if st.button("Send Task"):
            if not task_input:
                st.warning("Please enter a task input.")
            else:
                payload = {
                    "capability": agent_cap,
                    "input": task_input
                }
                try:
                    # Send task to orchestrator
                    res = requests.post("http://localhost:8000/api/agents/orchestrate", json=payload)
                    response_json = res.json()
                    if response_json.get("error"):
                        st.error(f"Error: {response_json['error']}")
                    else:
                        st.json(response_json)
                except Exception as e:
                    st.error(f"Failed to send task: {e}")
    except Exception as e:
        st.error(f"Failed to fetch agents for dropdown: {e}")
