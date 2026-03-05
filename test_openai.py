# test_openai.py
# Run this file to test if your Azure OpenAI credentials are set up correctly and you can make a successful API call.
import os
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Set OpenAI Azure credentials
openai.api_key = os.getenv("AZURE_OPENAI_KEY")
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_version = "2023-05-15"

MODEL_NAME = os.getenv("AZURE_OPENAI_MODEL")  # e.g., "gpt-35-turbo"

try:
    # Make a simple request to test authentication
    response = openai.ChatCompletion.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello in a friendly way."}
        ],
        temperature=0
    )

    print("✅ Authentication successful!")
    print("Response from model:")
    print(response['choices'][0]['message']['content'].strip())

except Exception as e:
    print("❌ Authentication failed or error:")
    print(e)