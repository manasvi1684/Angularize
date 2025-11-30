"""file_writer.py

Legacy/compat wrapper around project_file_writer. Kept minimal and safe.
"""

from typing import Dict, List, Tuple
from .project_file_writer import write_files, read_generated_file  # relative import for package layout

def write(project_root: str, files: Dict[str, str]) -> List[Tuple[str, bool, str]]:
    return write_files(project_root, files)

def read(project_root: str, rel_path: str) -> str:
    return read_generated_file(project_root, rel_path)
