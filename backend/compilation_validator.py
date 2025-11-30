# backend/compilation_validator.py
import os
import subprocess
from typing import List, Dict, Any

class CompilationValidator:
    @staticmethod
    def validate_typescript(generated_files: List[Dict[str, Any]], project_name: str,
                            project_dir: str = None, run_tsc: bool = False, timeout: int = 30) -> Dict[str, Any]:
        if not run_tsc:
            return {"valid": True, "skipped": True, "error_files": {}}
        if not project_dir:
            return {"valid": False, "skipped": False, "error": "project_dir required"}
        tsconfig = os.path.join(project_dir, "tsconfig.json")
        pkg = os.path.join(project_dir, "package.json")
        if not os.path.exists(tsconfig) or not os.path.exists(pkg):
            return {"valid": False, "skipped": False, "error": "tsconfig.json or package.json missing"}
        try:
            env = os.environ.copy()
            result = subprocess.run(
                ["npx", "-y", "-p", "typescript@latest", "tsc", "--noEmit", "--skipLibCheck"],
                cwd=project_dir, env=env, capture_output=True, text=True, timeout=timeout
            )
        except Exception as e:
            return {"valid": False, "skipped": False, "error": str(e)}
        if result.returncode == 0:
            return {"valid": True, "skipped": False, "output": result.stdout, "errors": []}
        combined = "\n".join([result.stdout or "", result.stderr or ""])
        error_files = {}
        for line in combined.splitlines():
            line = line.strip()
            if "warning TS" in line:
                continue
            if ".ts:" in line or ".ts(" in line:
                file_path = None
                if ".ts:" in line:
                    try:
                        before, _ = line.split(":", 1)
                        if before.endswith(".ts"):
                            file_path = before
                    except:
                        pass
                if not file_path and ".ts(" in line:
                    try:
                        before, _ = line.split("(", 1)
                        if before.endswith(".ts"):
                            file_path = before
                    except:
                        pass
                if file_path:
                    error_files.setdefault(file_path, []).append(line)
                    continue
            error_files.setdefault("<general>", []).append(line)
        return {"valid": False, "skipped": False, "output": combined, "error_files": error_files}
