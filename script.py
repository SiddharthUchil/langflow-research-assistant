import requests
import os
import uuid

url = "http://localhost:7860/api/v1/run/854e24be-6424-4adf-8255-48e14c6bb23f"  # The complete API endpoint URL for this flow

# Request payload configuration
payload = {"output_type": "chat", "input_type": "chat", "input_value": "hello world!"}
payload["session_id"] = str(uuid.uuid4())

headers = {
    "Content-Type": "application/json",
    "x-api-key": "your-langflow-api-key-here",  # Get from Langflow UI: Settings → API Keys
}

try:
    # Send API request
    response = requests.request("POST", url, json=payload, headers=headers)
    response.raise_for_status()  # Raise exception for bad status codes

    # Print response
    print(response.text)

except requests.exceptions.RequestException as e:
    print(f"Error making API request: {e}")
except ValueError as e:
    print(f"Error parsing response: {e}")
