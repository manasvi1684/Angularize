"""patch_engine.py

Provides a safe, minimal mechanism to apply small patches to generated files.
This is intentionally conservative: it supports replace-with and prepend/append operations.
"""

from typing import Tuple
from .project_file_writer import read_generated_file, write_files

def apply_patch_replace(project_root: str, rel_path: str, old: str, new: str) -> Tuple[bool, str]:
    try:
        content = read_generated_file(project_root, rel_path)
        if old not in content:
            return False, 'old text not found'
        content2 = content.replace(old, new)
        write_files(project_root, {rel_path: content2})
        return True, 'replaced'
    except Exception as e:
        return False, str(e)

def apply_patch_append(project_root: str, rel_path: str, append_text: str) -> Tuple[bool, str]:
    try:
        content = read_generated_file(project_root, rel_path)
        content2 = content + '\n' + append_text
        write_files(project_root, {rel_path: content2})
        return True, 'appended'
    except Exception as e:
        return False, str(e)
