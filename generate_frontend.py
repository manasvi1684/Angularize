import os
import sys
from dotenv import load_dotenv
from backend.agent_integration import AgentIntegration
from backend.project_manager import ProjectManager

# Load environment variables
load_dotenv(override=True)

def generate_frontend():
    project_name = "AngularizeFrontend"
    prompt = (
        "Create a modern, premium Angular 18+ application named 'Angularize'. "
        "This app will be the frontend for an AI code generator. "
        "It must have a dark mode, glassmorphism UI, and look extremely professional (like Vercel or Linear). "
        "Features needed: "
        "1. A Dashboard to view generated projects. "
        "2. A 'Generate' page with a form for Project Name and Prompt. It should POST to http://localhost:8000/generate. "
        "3. A 'Patch' page with a form for Project Path and Instructions. It should POST to http://localhost:8000/patch. "
        "4. A 'Run' button to launch apps via POST http://localhost:8000/run_app. "
        "Use standalone components, typed forms, and proper error handling. "
        "Include a sidebar for navigation and a top bar with the 'Angularize' logo."
    )
    
    print(f"🚀 Starting Frontend Generation: {project_name}")
    print(f"📝 Prompt: {prompt}")
    
    agent = AgentIntegration()
    
    # 1. Plan
    print("\n🧠 Planning project...")
    plan = agent.plan_project(prompt, project_name)
    print(f"   Plan created with {len(plan.get('structure', []))} files.")
    
    # 2. Generate
    print("\n✍️  Generating code...")
    generated_files = agent.generate_code(plan, prompt)
    
    # 3. Write to disk
    print("\n💾 Writing files to disk...")
    pm = ProjectManager(project_name)
    pm._create_structure(generated_files, write_files=True, run_install=True)
    
    print(f"\n✅ Frontend generated at: {os.path.join(os.getcwd(), project_name)}")
    print("👉 Run 'npm start' in that directory to launch the UI.")

if __name__ == "__main__":
    generate_frontend()
