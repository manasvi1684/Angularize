#!/usr/bin/env python3
"""
End-to-end test for Angular application generation
"""
import requests
import json
import time
import sys

API_URL = "http://127.0.0.1:8000"

def test_generation():
    """Test generating a complete Angular application"""
    
    print("=" * 60)
    print("🚀 Testing Angular Application Generation")
    print("=" * 60)
    
    # Test prompt: A simple but complete application
    test_prompt = """
    Create a simple Task Manager application with the following features:
    - A modern, clean UI with a sidebar navigation
    - A dashboard showing task statistics (total tasks, completed, pending)
    - A task list component with ability to add, edit, and delete tasks
    - Each task should have: title, description, status (pending/completed), and due date
    - Use a dark theme with gradient colors (blue to purple)
    - Include a simple task service to manage task state
    - Add routing for Dashboard and Task List views
    - Use Angular Material or Bootstrap for UI components
    """
    
    project_name = "TaskManager-Test"
    
    print(f"\n📝 Project Name: {project_name}")
    print(f"📋 Prompt: {test_prompt.strip()}")
    print("\n⏳ Sending generation request...")
    
    payload = {
        "project_name": project_name,
        "prompt": test_prompt
    }
    
    try:
        start_time = time.time()
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=300  # 5 minute timeout
        )
        elapsed = time.time() - start_time
        
        print(f"\n⏱️  Request completed in {elapsed:.2f} seconds")
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Generation successful!")
            print(f"📁 Project Path: {result.get('path')}")
            print(f"📊 Status: {result.get('status')}")
            
            if result.get('status') == 'error':
                print("\n❌ Errors encountered:")
                for error in result.get('errors', []):
                    print(f"   - {error}")
                return False
            
            print("\n" + "=" * 60)
            print("✨ Application generated successfully!")
            print("=" * 60)
            return True
            
        else:
            print(f"\n❌ Generation failed with status {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("\n⏱️  Request timed out (>5 minutes)")
        return False
    except requests.exceptions.ConnectionError:
        print("\n❌ Could not connect to backend. Is it running on port 8000?")
        return False
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get(f"{API_URL}/docs", timeout=5)
        return response.status_code == 200
    except:
        return False

if __name__ == "__main__":
    print("\n🔍 Checking backend status...")
    if not check_backend():
        print("❌ Backend is not running on http://127.0.0.1:8000")
        print("   Please start it with: python run.py")
        sys.exit(1)
    
    print("✅ Backend is running")
    
    success = test_generation()
    sys.exit(0 if success else 1)
