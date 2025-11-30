import os
import sys
import shutil
import subprocess

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__))))

from backend.agent_integration import AgentIntegration
from backend.project_manager import ProjectManager

def verify_flow():
    project_name = "CounterAppRefined"
    prompt = "A modern counter app with increment, decrement, and reset buttons. Use a dark mode card UI."
    
    print(f"🚀 Starting End-to-End Verification: {project_name}")
    print(f"📝 Prompt: {prompt}")
    
    # Clean up previous run
    if os.path.exists(project_name):
        shutil.rmtree(project_name)
    
    agent = AgentIntegration()
    
    # 1. Plan
    print("\n🧠 Planning project...")
    plan = agent.plan_project(prompt, project_name)
    print(f"   Plan created with {len(plan.get('structure', []))} files.")
    
    # 2. Generate
    print("\n✍️  Generating code (this calls Sanitizer & Validator)...")
    # generate_code handles the full loop including validation and file writing
    agent.generate_code(plan, prompt)
    
    # 3. Verify Output
    print("\n🔍 Verifying generated project...")
    
    # Check for variables.scss
    if os.path.exists(f"{project_name}/src/styles/variables.scss"):
        print("   ✅ src/styles/variables.scss exists")
    else:
        print("   ❌ src/styles/variables.scss MISSING")
        
    # Check TypeScript version
    import json
    with open(f"{project_name}/package.json") as f:
        pkg = json.load(f)
        ts = pkg["devDependencies"].get("typescript")
        if ts == "~5.5.0":
            print(f"   ✅ TypeScript version is {ts}")
        else:
            print(f"   ❌ TypeScript version is {ts} (Expected ~5.5.0)")

    # 4. Run Build (The ultimate test)
    print("\n📦 Running 'npm install' (this might take a minute)...")
    try:
        subprocess.run(["npm", "install"], cwd=project_name, check=True, capture_output=True)
        print("   ✅ npm install succeeded")
    except subprocess.CalledProcessError as e:
        print(f"   ❌ npm install FAILED:\n{e.stderr.decode()}")
        return

    print("\n🔨 Running 'npm run build'...")
    try:
        subprocess.run(["npm", "run", "build"], cwd=project_name, check=True, capture_output=True)
        print("   ✅ npm run build succeeded! The app is valid.")
    except subprocess.CalledProcessError as e:
        print(f"   ❌ npm run build FAILED:\n{e.stderr.decode()}")
        return

    print("\n🎉 End-to-End Verification PASSED!")

if __name__ == "__main__":
    verify_flow()
