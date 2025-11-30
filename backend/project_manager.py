# backend/project_manager.py

"""
project_manager.py

Simple manager for running generated Angular project,
compatible with the new project_file_writer functions.
"""

import os
import subprocess
from typing import Any, Dict

from backend.project_file_writer import write_files


class ProjectManager:
    """
    Very lightweight wrapper to keep backward compatibility with your frontend's /run endpoint.
    Only handles the "run" part (npm start or ng serve).
    """

    def __init__(self, path: str):
        self.project_path = path

    def run_project(self) -> Dict[str, Any]:
        """
        Runs the Angular project (npm start).
        Returns stdout/stderr so frontend can display logs if needed.
        """

        if not os.path.isdir(self.project_path):
            raise FileNotFoundError(f"Project path not found: {self.project_path}")

        # Choose command (npm start)
        cmd = ["npm", "start"]

        try:
            proc = subprocess.Popen(
                cmd,
                cwd=self.project_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            # Do NOT wait for completion — return PID so frontend knows it started
            return {
                "status": "running",
                "pid": proc.pid,
                "cmd": "npm start",
                "cwd": self.project_path
            }
        except Exception as e:
            raise RuntimeError(f"Failed to run project: {e}")
