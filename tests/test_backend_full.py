import requests
import json
import time

url = "http://localhost:8000/generate"
payload = {
    "prompt": "Create a Task Manager app with add, edit, delete functionality and local storage persistence.",
    "project_name": "task-manager-test"
}

print(f"🚀 Sending request to {url}...")
try:
    start_time = time.time()
    response = requests.post(url, json=payload, timeout=600) # 10 min timeout
    end_time = time.time()
    
    print(f"⏱️ Time taken: {end_time - start_time:.2f}s")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Success!")
        print(f"Project Name: {data.get('project_name')}")
        print(f"Files Generated: {len(data.get('files', []))}")
    else:
        print("❌ Error Response:")
        print(response.text)

except Exception as e:
    print(f"❌ Request failed: {e}")
