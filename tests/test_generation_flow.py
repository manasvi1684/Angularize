#!/usr/bin/env python3
"""
Test script to verify the Angular application generation flow.
This tests the complete pipeline from planning to code generation.
"""

import os
import sys
import json
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))

from backend.agent_integration import AgentIntegration

def test_api_key():
    """Test if API key is loaded correctly."""
    print("=" * 60)
    print("TEST 1: API Key Loading")
    print("=" * 60)
    
    agent = AgentIntegration()
    
    if agent.api_key:
        print(f"✅ API Key loaded: {agent.api_key[:20]}...")
        print(f"✅ Using model: {agent.model}")
        return True
    else:
        print("❌ API Key not found!")
        return False

def test_project_planning():
    """Test project planning phase."""
    print("\n" + "=" * 60)
    print("TEST 2: Project Planning")
    print("=" * 60)
    
    agent = AgentIntegration()
    
    try:
        prompt = "Create a simple counter application with increment and decrement buttons"
        project_name = "test-counter"
        
        print(f"Prompt: {prompt}")
        print(f"Project: {project_name}")
        print("\nCalling plan_project...")
        
        plan = agent.plan_project(prompt, project_name)
        
        print("\n✅ Plan generated successfully!")
        print(f"Project Name: {plan.get('project_name')}")
        print(f"Files to generate: {len(plan.get('structure', []))}")
        print("\nFile structure:")
        for file in plan.get('structure', [])[:10]:  # Show first 10
            print(f"  - {file}")
        if len(plan.get('structure', [])) > 10:
            print(f"  ... and {len(plan.get('structure', [])) - 10} more")
        
        # Validate plan structure
        if 'structure' not in plan or not plan['structure']:
            print("⚠️  Warning: No files in structure!")
            return False
        
        required_files = ['src/app/app.component.ts', 'package.json', 'angular.json']
        missing = [f for f in required_files if f not in plan['structure']]
        if missing:
            print(f"⚠️  Warning: Missing required files: {missing}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during planning: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_single_file_generation():
    """Test generating a single file."""
    print("\n" + "=" * 60)
    print("TEST 3: Single File Generation")
    print("=" * 60)
    
    agent = AgentIntegration()
    
    try:
        file_path = "src/app/test.component.ts"
        project_name = "test-app"
        user_prompt = "A simple test component"
        
        print(f"Generating: {file_path}")
        
        content = agent._generate_single_file(file_path, project_name, user_prompt)
        
        print(f"\n✅ File generated! Length: {len(content)} characters")
        print("\nFirst 500 characters:")
        print("-" * 60)
        print(content[:500])
        print("-" * 60)
        
        # Validate content
        if "```" in content:
            print("⚠️  Warning: File contains markdown code blocks!")
        
        if "@Component" in content:
            print("✅ Contains @Component decorator")
        
        if "standalone: true" in content:
            print("✅ Contains standalone: true")
        else:
            print("⚠️  Warning: Missing standalone: true")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during file generation: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "ANGULARIZE BACKEND TEST SUITE" + " " * 18 + "║")
    print("╚" + "=" * 58 + "╝")
    
    results = []
    
    # Test 1: API Key
    results.append(("API Key Loading", test_api_key()))
    
    # Test 2: Project Planning
    if results[0][1]:  # Only if API key is loaded
        results.append(("Project Planning", test_project_planning()))
    else:
        print("\n⏭️  Skipping remaining tests due to API key failure")
        results.append(("Project Planning", None))
    
    # Test 3: Single File Generation
    if results[1][1]:  # Only if planning worked
        results.append(("Single File Generation", test_single_file_generation()))
    else:
        print("\n⏭️  Skipping file generation test due to planning failure")
        results.append(("Single File Generation", None))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test_name, result in results:
        if result is True:
            status = "✅ PASSED"
        elif result is False:
            status = "❌ FAILED"
        else:
            status = "⏭️  SKIPPED"
        print(f"{test_name:.<40} {status}")
    
    passed = sum(1 for _, r in results if r is True)
    total = len([r for _, r in results if r is not None])
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total and total > 0:
        print("\n🎉 All tests passed! Your backend is ready to generate Angular apps.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
