# main.py
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any

# Import the modules you already have in backend/
from backend.agent_integration import generate_files
from backend.project_file_writer import write_files
from backend.project_manager import ProjectManager  # original run logic
from backend.gemini_client import GeminiClient
from backend.route_patcher import auto_patch_routes  # route patcher we added earlier

app = FastAPI(title="Angularize Generator Backend")

# Allow the frontend to call (adjust origins if necessary)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://localhost:4201"],  # adjust if you serve frontend on another port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load env
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    # Do not crash: you may prefer to raise on startup. Here we will allow start but endpoint will fail with clear message.
    print("Warning: GOOGLE_API_KEY not set. /generate will fail until set.")

# Default frontend root (user-confirmed)
DEFAULT_FRONTEND_ROOT = os.environ.get(
    "FRONTEND_ROOT", "/Users/manasvigupta/Desktop/Angularize/frontend-skeleton"
)

# Initialize Gemini client wrapper (your gemini_client.py should expose GeminiClient(api_key) with generate_text(prompt))
def get_gemini():
    if not GOOGLE_API_KEY:
        raise RuntimeError("GOOGLE_API_KEY not configured in environment.")
    return GeminiClient(api_key=GOOGLE_API_KEY)

def send_prompt_fn(prompt: str) -> str:
    """
    Minimal wrapper used by agent_integration.generate_files.
    Must return a text string (the model response).
    """
    client = get_gemini()
    return client.generate_text(prompt)

# Request/response models
class GenerateRequest(BaseModel):
    description: str
    instructions: str = ""
    frontend_root: str | None = None

class GenerateResponse(BaseModel):
    written: Dict[str, str]
    routes: Dict[str, Any] | None = None

class RunRequest(BaseModel):
    project_path: str

@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    frontend_root = req.frontend_root or DEFAULT_FRONTEND_ROOT

    if not os.path.isabs(frontend_root):
        raise HTTPException(status_code=400, detail="frontend_root must be an absolute path.")

    if not os.path.isdir(frontend_root):
        raise HTTPException(status_code=400, detail=f"Frontend root not found: {frontend_root}")

    # 1) Call LLM once and parse the JSON mapping
    try:
        files_map = generate_files(send_prompt_fn, req.description, req.instructions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"LLM error: {type(e).__name__}: {e}")

    # 2) Write files into src/app/generated safely
    try:
        write_results = write_files(frontend_root, files_map)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"File write error: {type(e).__name__}: {e}")

    # 3) Try to auto-patch routes (best-effort)
    try:
        route_result = auto_patch_routes(frontend_root, files_map)
    except Exception as e:
        route_result = {"error": f"{type(e).__name__}: {e}"}

    response_written = {r[0]: ("ok" if r[1] else r[2]) for r in write_results}
    return {"written": response_written, "routes": route_result}

@app.post("/run")
def run(req: RunRequest):
    """
    Existing run endpoint — calls your ProjectManager to start / run the generated project.
    This keeps compatibility with your frontend's run button.
    """
    try:
        pm = ProjectManager(path=req.project_path)
        result = pm.run_project()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"{type(e).__name__}: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
