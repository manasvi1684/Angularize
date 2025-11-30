#!/usr/bin/env python3
"""
Test with a very simple application
"""
import requests
import json
import time
import sys

API_URL = "http://127.0.0.1:8000"

def test_simple_generation():
    """Test generating a very simple Angular application"""
    
    print("=" * 60)
    print("🚀 Testing Simple Angular Application Generation")
    print("=" * 60)
    
    # Very simple prompt
    test_prompt = """
    Create a simple Counter application with:
    - A display showing the current count (starting at 0)
    - An increment button (+1)
    - A decrement button (-1)
    - A reset button
    - Clean, centered layout with some styling
    - NO external dependencies (no Material, no Bootstrap)
    - Just basic Angular components
    """
    
    project_name = "SimpleCounter"
    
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
            timeout=600  # 10 minute timeout
        )
        elapsed = time.time() - start_time
        
        print(f"\n⏱️  Request completed in {elapsed:.2f} seconds ({elapsed/60:.1f} minutes)")
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Generation successful!")
            print(f"📁 Project Path: {result.get('path')}")
            print(f"📊 Status: {result.get('status')}")
            
            if result.get('status') == 'error':
                print("\n❌ Errors encountered:")
                errors = result.get('errors', [])
                print(f"   Total errors: {len(errors)}")
                # Show first 10 errors
                for i, error in enumerate(errors[:10]):
                    print(f"   {i+1}. {error}")
                if len(errors) > 10:
                    print(f"   ... and {len(errors)-10} more errors")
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
        print("\n⏱️  Request timed out")
        return False
    except requests.exceptions.ConnectionError:
        print("\n❌ Could not connect to backend.")
        return False
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_simple_generation()
    sys.exit(0 if success else 1)
