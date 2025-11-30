# backend/validators.py
"""
Simple validators utility used by TypeScript generators and sanitizers.
Provides ensure_properties(obj, required_defaults) to add missing keys.
"""

from typing import Dict, Any

def ensure_properties(obj: Dict[str, Any], required: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ensure 'obj' contains all keys from 'required'.
    For any missing key, add it with the provided default value.
    Returns the modified object (same reference).
    """
    if obj is None:
        obj = {}
    for k, default in required.items():
        if k not in obj:
            obj[k] = default() if callable(default) else default
    return obj

def ensure_angular_files(plan: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ensure the project plan includes critical Angular files.
    If missing, adds them to the structure list.
    """
    structure = plan.get("structure", [])
    if not isinstance(structure, list):
        structure = []
    
    # Convert all to strings just in case
    structure = [str(f) for f in structure]
    
    required = [
        "src/main.ts",
        "src/index.html",
        "src/styles.scss",
        "src/app/app.component.ts",
        "src/app/app.component.html",
        "src/app/app.routes.ts",
        "src/app/app.config.ts",
        "angular.json",
        "package.json",
        "tsconfig.json",
        "tsconfig.app.json"
    ]
    
    for req in required:
        if req not in structure:
            structure.append(req)
            
    plan["structure"] = structure
    return plan
