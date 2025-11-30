#!/usr/bin/env python3
"""
Complete End-to-End Test for Angularize
Tests: Backend API → Generation → Compilation → Running
"""
import requests
import json
import time
import sys
import os
import subprocess
import shutil

API_URL = "http://127.0.0.1:8000"
BASE_DIR = "/Users/manasvigupta/Desktop/Angularize"

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def check_backend():
    """Check if backend is running"""
    print_section("🔍 Step 1: Checking Backend Status")
    try:
        response = requests.get(f"{API_URL}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running on http://127.0.0.1:8000")
            return True
        else:
            print(f"❌ Backend returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Backend is not running: {e}")
        print("   Please start it with: python run.py")
        return False

def check_streamlit():
    """Check if Streamlit frontend is running"""
    print_section("🔍 Step 2: Checking Frontend Status")
    try:
        response = requests.get("http://localhost:8501/_stcore/health", timeout=5)
        if response.status_code == 200:
            print("✅ Streamlit frontend is running on http://localhost:8501")
            return True
        else:
            print(f"⚠️  Streamlit returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"⚠️  Streamlit frontend check failed: {e}")
        print("   (Optional) Start it with: streamlit run streamlit_app.py")
        return False

def generate_application(project_name, prompt):
    """Generate an Angular application via API"""
    print_section(f"🚀 Step 3: Generating Application '{project_name}'")
    
    print(f"\n📝 Project Name: {project_name}")
    print(f"📋 Prompt:\n{prompt.strip()}\n")
    print("⏳ Sending generation request...")
    print("   (This will take 2-5 minutes...)\n")
    
    payload = {
        "project_name": project_name,
        "prompt": prompt
    }
    
    try:
        start_time = time.time()
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=600  # 10 minute timeout
        )
        elapsed = time.time() - start_time
        
        print(f"\n⏱️  Request completed in {elapsed:.2f} seconds ({elapsed/60:.2f} minutes)")
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✅ Generation API call successful!")
            print(f"📁 Project Path: {result.get('path')}")
            print(f"📊 Status: {result.get('status')}")
            
            if result.get('status') == 'error':
                print("\n❌ Errors encountered during generation:")
                for error in result.get('errors', [])[:10]:  # Show first 10 errors
                    print(f"   - {error}")
                return None
            
            return result.get('path')
            
        else:
            print(f"\n❌ Generation failed with status {response.status_code}")
            print(f"Response: {response.text[:500]}")
            return None
            
    except requests.exceptions.Timeout:
        print("\n⏱️  Request timed out (>10 minutes)")
        return None
    except requests.exceptions.ConnectionError:
        print("\n❌ Could not connect to backend.")
        return None
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return None

def check_project_structure(project_path):
    """Verify that all critical files exist"""
    print_section("📁 Step 4: Verifying Project Structure")
    
    if not os.path.exists(project_path):
        print(f"❌ Project directory does not exist: {project_path}")
        return False
    
    required_files = [
        'package.json',
        'angular.json',
        'tsconfig.json',
        'tsconfig.app.json',
        'src/main.ts',
        'src/index.html',
        'src/styles.scss',
        'src/app/app.component.ts',
        'src/app/app.component.html',
        'src/app/app.component.scss',
        'src/app/app.config.ts',
        'src/app/app.routes.ts',
    ]
    
    missing_files = []
    existing_files = []
    
    for file in required_files:
        full_path = os.path.join(project_path, file)
        if os.path.exists(full_path):
            existing_files.append(file)
        else:
            missing_files.append(file)
    
    print(f"\n✅ Found {len(existing_files)}/{len(required_files)} required files")
    
    if missing_files:
        print(f"\n⚠️  Missing {len(missing_files)} file(s):")
        for file in missing_files:
            print(f"   - {file}")
    
    # Count all generated files
    total_files = 0
    for root, dirs, files in os.walk(os.path.join(project_path, 'src')):
        total_files += len(files)
    
    print(f"\n📊 Total files in src/: {total_files}")
    
    return len(missing_files) == 0

def check_compilation(project_path):
    """Run TypeScript compilation check"""
    print_section("🔧 Step 5: Running TypeScript Compilation Check")
    
    print(f"📂 Project: {project_path}")
    print("⏳ Running: npx tsc --noEmit\n")
    
    try:
        result = subprocess.run(
            ['npx', 'tsc', '--noEmit'],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=120
        )
        
        if result.returncode == 0:
            print("✅ TypeScript compilation successful! No errors found.")
            return True, []
        else:
            print(f"❌ TypeScript compilation failed with {result.returncode} exit code")
            
            # Parse errors
            errors = result.stdout.split('\n') if result.stdout else []
            error_count = len([e for e in errors if e.strip() and '.ts(' in e])
            
            print(f"\n📊 Found approximately {error_count} TypeScript errors")
            print("\n🔍 First 20 errors:")
            print("-" * 70)
            error_lines = [e for e in errors if e.strip()][:20]
            for error in error_lines:
                print(error)
            
            return False, errors
            
    except subprocess.TimeoutExpired:
        print("❌ Compilation check timed out after 120 seconds")
        return False, []
    except Exception as e:
        print(f"❌ Error running compilation check: {e}")
        return False, []

def try_build(project_path):
    """Try to build the project"""
    print_section("🏗️  Step 6: Attempting Production Build")
    
    print(f"📂 Project: {project_path}")
    print("⏳ Running: ng build --configuration production\n")
    
    try:
        result = subprocess.run(
            ['npx', 'ng', 'build', '--configuration', 'production'],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.returncode == 0:
            print("✅ Production build successful!")
            
            # Check dist folder
            dist_path = os.path.join(project_path, 'dist')
            if os.path.exists(dist_path):
                size = sum(os.path.getsize(os.path.join(dirpath, f))
                          for dirpath, _, filenames in os.walk(dist_path)
                          for f in filenames)
                print(f"📦 Build size: {size / 1024:.2f} KB")
            
            return True
        else:
            print(f"❌ Build failed with exit code {result.returncode}")
            
            if result.stderr:
                print("\n🔍 Build errors (first 30 lines):")
                print("-" * 70)
                error_lines = result.stderr.split('\n')[:30]
                for line in error_lines:
                    if line.strip():
                        print(line)
            
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Build timed out after 300 seconds")
        return False
    except Exception as e:
        print(f"❌ Error running build: {e}")
        return False

def generate_report(results):
    """Generate final test report"""
    print_section("📊 FINAL TEST REPORT")
    
    print("\n┌─────────────────────────────────────────────────────────┐")
    print("│                    TEST RESULTS                         │")
    print("└─────────────────────────────────────────────────────────┘")
    
    status_icon = lambda x: "✅" if x else "❌"
    
    print(f"\n{status_icon(results['backend'])} Backend Running")
    print(f"{status_icon(results['frontend'])} Frontend Running (optional)")
    print(f"{status_icon(results['generation'])} Application Generated")
    print(f"{status_icon(results['structure'])} Project Structure Valid")
    print(f"{status_icon(results['compilation'])} TypeScript Compilation")
    print(f"{status_icon(results['build'])} Production Build")
    
    # Calculate score
    mandatory_tests = ['backend', 'generation', 'structure']
    mandatory_passed = sum([results[key] for key in mandatory_tests])
    
    total_tests = len([k for k in results if k != 'project_path' and k != 'errors'])
    total_passed = sum([results[k] for k in results if isinstance(results[k], bool)])
    
    print(f"\n📈 Score: {total_passed}/{total_tests} tests passed")
    
    if results['compilation'] and results['build']:
        print("\n🎉 SUCCESS! Application generated without errors!")
        print("   The generated Angular app compiles and builds successfully.")
        return True
    elif results['generation'] and results['structure']:
        print("\n⚠️  PARTIAL SUCCESS!")
        print("   Application was generated with structure intact.")
        if not results['compilation']:
            print("   However, TypeScript compilation has errors.")
            print(f"   Found ~{len(results.get('errors', []))} compilation issues.")
        if not results['build']:
            print("   Production build failed.")
        print("\n💡 Recommendation: Review and fix the TypeScript errors.")
        return False
    else:
        print("\n❌ FAILED! Critical issues in generation process.")
        return False

def main():
    """Main test flow"""
    print("\n" + "=" * 70)
    print("  🚀 ANGULARIZE END-TO-END TEST SUITE")
    print("=" * 70)
    print("\nThis test will:")
    print("  1. Check if backend and frontend are running")
    print("  2. Generate a new Angular application")
    print("  3. Verify project structure")
    print("  4. Check TypeScript compilation")
    print("  5. Attempt production build")
    print("  6. Generate detailed report")
    
    # Test configuration
    project_name = "Counter-E2E-Test"
    test_prompt = """
    Create a simple Counter application with:
    - A clean, modern UI with centered content
    - Display the current count in large text
    - Three buttons: Increment (+1), Decrement (-1), and Reset (to 0)
    - Use a gradient background (from blue to purple)
    - Use Angular standalone components
    - Keep it simple with minimal dependencies
    - Use SCSS for styling
    """
    
    results = {
        'backend': False,
        'frontend': False,
        'generation': False,
        'structure': False,
        'compilation': False,
        'build': False,
        'project_path': None,
        'errors': []
    }
    
    # Step 1: Check backend
    results['backend'] = check_backend()
    if not results['backend']:
        print("\n❌ Cannot proceed without backend. Exiting.")
        sys.exit(1)
    
    # Step 2: Check frontend (optional)
    results['frontend'] = check_streamlit()
    
    # Step 3: Generate application
    project_path = generate_application(project_name, test_prompt)
    if project_path:
        results['generation'] = True
        results['project_path'] = project_path
    else:
        print("\n❌ Generation failed. Cannot proceed with further tests.")
        generate_report(results)
        sys.exit(1)
    
    # Step 4: Check structure
    results['structure'] = check_project_structure(project_path)
    
    # Step 5: Check compilation
    if results['structure']:
        compilation_ok, errors = check_compilation(project_path)
        results['compilation'] = compilation_ok
        results['errors'] = errors
    
    # Step 6: Try build
    if results['structure']:
        results['build'] = try_build(project_path)
    
    # Generate report
    success = generate_report(results)
    
    # Print next steps
    if success:
        print("\n" + "=" * 70)
        print("  🎯 NEXT STEPS")
        print("=" * 70)
        print(f"\n1. Navigate to project:")
        print(f"   cd {project_path}")
        print(f"\n2. Run the application:")
        print(f"   ng serve")
        print(f"\n3. Open in browser:")
        print(f"   http://localhost:4200")
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
