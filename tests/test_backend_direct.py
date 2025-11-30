import requests
import json

url = "http://localhost:8000/generate"
payload = {
    "prompt": "Create a simple counter app",
    "project_name": "test-counter-api"
}

try:
    print(f"Sending request to {url}...")
    response = requests.post(url, json=payload, timeout=300)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print("Success!")
        print(f"Project Name: {data.get('project_name')}")
        print(f"Files Generated: {len(data.get('files', []))}")
    else:
        print("Error Response:")
        print(response.text)
except Exception as e:
    print(f"Request failed: {e}")
