"""project_file_writer.py

Safe file writer that restricts writes to src/app/generated inside a given project root.
Provides:
- ensure_generated_root(project_root)
- sanitize_and_resolve_target(project_root, rel_target)
- write_files(project_root, files_dict)
- read_generated_file(project_root, rel_path)
"""

import os
from typing import Dict, List, Tuple

GENERATED_SUBPATH = os.path.join('src', 'app', 'generated')

def _abspath(project_root: str, rel_path: str) -> str:
    return os.path.normpath(os.path.join(project_root, rel_path))

def _is_within(parent: str, child: str) -> bool:
    parent_real = os.path.realpath(parent)
    child_real = os.path.realpath(child)
    try:
        return os.path.commonpath([parent_real, child_real]) == parent_real
    except Exception:
        return False

def ensure_generated_root(project_root: str) -> str:
    gen_root = _abspath(project_root, GENERATED_SUBPATH)
    os.makedirs(gen_root, exist_ok=True)
    return gen_root

def sanitize_and_resolve_target(project_root: str, rel_target: str) -> str:
    rel_target = rel_target.lstrip('/\\')
    abs_target = _abspath(project_root, os.path.join(GENERATED_SUBPATH, rel_target))
    gen_root = _abspath(project_root, GENERATED_SUBPATH)
    if not _is_within(gen_root, abs_target):
        raise ValueError(f"Target path escapes generated directory: {rel_target}")
    return abs_target

def write_files(project_root: str, files: Dict[str, str]) -> List[Tuple[str, bool, str]]:
    results = []
    gen_root = ensure_generated_root(project_root)

    for rel_path, content in files.items():
        try:
            abs_path = sanitize_and_resolve_target(project_root, rel_path)
            dirname = os.path.dirname(abs_path)
            os.makedirs(dirname, exist_ok=True)
            with open(abs_path, 'w', encoding='utf-8') as fh:
                fh.write(content)
            rel_to_gen = os.path.relpath(abs_path, gen_root)
            results.append((rel_to_gen, True, 'written'))
        except Exception as e:
            results.append((rel_path, False, f'error: {e}'))
    return results

def read_generated_file(project_root: str, rel_path: str) -> str:
    abs_path = sanitize_and_resolve_target(project_root, rel_path)
    with open(abs_path, 'r', encoding='utf-8') as fh:
        return fh.read()
