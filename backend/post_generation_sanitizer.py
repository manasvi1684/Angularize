"""post_generation_sanitizer.py

Lightweight sanitization after files are generated:
- ensure no binary content
- ensure line endings are unix-style
- optionally run simple regex-based fixes
"""

import re
from typing import Iterable

def is_text(s: str) -> bool:
    # crude heuristic: no null bytes
    return '\x00' not in s

def sanitize_content(content: str) -> str:
    # unify line endings
    content = content.replace('\r\n', '\n').replace('\r', '\n')
    # remove accidental very long binary-like strings (heuristic)
    if not is_text(content):
        raise ValueError('Binary data detected in content')
    return content

def sanitize_generated_files(project_root: str, rel_paths: Iterable[str]) -> dict:
    # returns mapping rel_path -> (ok_bool, message)
    from .project_file_writer import sanitize_and_resolve_target, read_generated_file, write_files
    results = {}
    for rel in rel_paths:
        try:
            # read, sanitize, write back
            content = read_generated_file(project_root, rel)
            clean = sanitize_content(content)
            write_files(project_root, {rel: clean})
            results[rel] = (True, 'sanitized')
        except Exception as e:
            results[rel] = (False, str(e))
    return results
