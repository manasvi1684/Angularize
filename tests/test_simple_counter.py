#!/usr/bin/env python3
"""Simple test to generate a counter app and see detailed errors"""
import requests
import json

API_URL = "http://127.0.0.1:8000"

print("Sending generation request...")
payload = {
    "project_name": "SimpleCounter",
    "prompt": "Create a simple counter with increment and decrement buttons. Keep it minimal."
}

response = requests.post(f"{API_URL}/generate", json=payload, timeout=300)

print(f"\nStatus Code: {response.status_code}")
print(f"Response: {json.dumps(response.json(), indent=2)}")
