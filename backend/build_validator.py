"""build_validator.py

Lightweight validator for generated Angular TypeScript files.

This is intentionally conservative and does NOT execute external build tools.
It performs:
- presence checks for tsconfig.json / package.json under frontend root
- simple sanity checks on generated files (basic file extension checks and small heuristics)

If you want full compile-time validation, run `npm run build` or `ng build` in your frontend locally.
"""

import os
from typing import Iterable, Tuple

ALLOWED_EXTENSIONS = {'.ts', '.html', '.scss', '.css', '.json'}

def frontend_has_basic_files(frontend_root: str) -> Tuple[bool, str]:
    tsconfig = os.path.join(frontend_root, 'tsconfig.json')
    pkg = os.path.join(frontend_root, 'package.json')
    if not os.path.exists(tsconfig):
        return False, 'tsconfig.json missing'
    if not os.path.exists(pkg):
        return False, 'package.json missing'
    return True, 'ok'

def quick_validate_generated_files(frontend_root: str, rel_paths: Iterable[str]) -> dict:
    """
    Basic checks on generated files. Returns mapping rel_path -> (ok_bool, message).
    Does NOT attempt to compile, only static heuristics.
    """
    results = {}
    for rel in rel_paths:
        path = os.path.join(frontend_root, 'src', 'app', 'generated', rel)
        if not os.path.exists(path):
            results[rel] = (False, 'not found')
            continue
        _, ext = os.path.splitext(path)
        if ext.lower() not in ALLOWED_EXTENSIONS:
            results[rel] = (False, f'unexpected extension {ext}')
            continue
        # tiny heuristic: TypeScript files should contain at least one 'export' or 'class' or 'Component'
        try:
            with open(path, 'r', encoding='utf-8') as fh:
                txt = fh.read()
            if ext == '.ts':
                if ('export ' not in txt) and ('class ' not in txt) and ('@Component' not in txt):
                    results[rel] = (False, 'ts file looks suspiciously minimal (no export/class/@Component)')
                    continue
        except Exception as e:
            results[rel] = (False, f'read error: {e}')
            continue
        results[rel] = (True, 'ok')
    return results
