"""
agent_integration.py

Composes prompts, parses Gemini responses,
validates JSON, validates relative paths,
and exposes generate_files().
"""

import json
import re
from typing import Callable, Dict

# conservative allowed path pattern
_ALLOWED_PATH_RE = re.compile(r'^[A-Za-z0-9_\-./]+$')


# -----------------------------
# PATH VALIDATION
# -----------------------------
def _validate_rel_path(rel_path: str) -> None:
    if not isinstance(rel_path, str):
        raise ValueError("Path must be a string.")

    if rel_path.startswith(('/', '\\')):
        raise ValueError("Paths must be relative (no leading slash).")

    if '..' in rel_path.replace('\\', '/').split('/'):
        raise ValueError("Relative paths must not contain '..' segments.")

    if not _ALLOWED_PATH_RE.match(rel_path):
        raise ValueError(f"Path contains illegal characters: {rel_path}")


# -----------------------------
# JSON EXTRACTION
# -----------------------------
def _extract_json_object(text: str) -> str:
    start = text.find('{')
    end = text.rfind('}')

    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object found in LLM output.")

    snippet = text[start:end+1]

    # fix nested braces
    stack = 0
    for i, ch in enumerate(snippet):
        if ch == '{':
            stack += 1
        elif ch == '}':
            stack -= 1
            if stack == 0:
                return snippet[:i+1]

    return snippet


# -----------------------------
# JSON PARSER
# -----------------------------
def parse_llm_json_output(text: str) -> Dict[str, str]:
    try:
        obj = json.loads(text)
    except Exception:
        snippet = _extract_json_object(text)
        obj = json.loads(snippet)

    if not isinstance(obj, dict):
        raise ValueError("LLM output JSON is not an object.")

    files = {}

    for k, v in obj.items():
        if not isinstance(k, str):
            raise ValueError("Keys must be strings.")

        _validate_rel_path(k)

        if isinstance(v, (dict, list)):
            files[k] = json.dumps(v, indent=2)
        else:
            files[k] = str(v)

    return files


# -----------------------------
# CLEAN & STRICT PROMPT (THE ONLY ONE)
# -----------------------------
def _make_prompt(description: str, instructions: str = "") -> str:
    return f"""
You are an expert Angular 18 generator.

FOLLOW THESE RULES EXACTLY.

===========================
FOLDER + FILE STRUCTURE
===========================
You MUST output ONLY this structure:

pages/<pageName>/<pageName>.component.ts
pages/<pageName>/<pageName>.component.html
pages/<pageName>/<pageName>.component.scss

WHERE:
- <pageName> MUST be kebab-case (lowercase, hyphens only)
  e.g. task-manager, resume-editor, student-list

DO NOT output:
- generated/pages/...
- src/app/generated/...
- src/...
- /pages/...

===========================
CLASS NAME RULE (CRITICAL)
===========================
The component class name MUST be derived from <pageName>:

1. Split by hyphens
2. Capitalize each part
3. Append "Component"

Examples:
- "task-manager" → TaskManagerComponent
- "resume-editor" → ResumeEditorComponent
- "invoice" → InvoiceComponent

Your .ts file MUST export EXACTLY this class name.

===========================
ANGULAR RULES
===========================
Use Angular 18 standalone components:

@Component({{
  standalone: true,
  selector: 'app-<pageName>',
  templateUrl: './<pageName>.component.html',
  styleUrls: ['./<pageName>.component.scss']
}})

Use minimal imports.

===========================
OUTPUT FORMAT
===========================
- Return ONLY a JSON object.
- Keys = VALID relative file paths starting with "pages/".
- Values = the full string file contents.
- DO NOT return text outside JSON.

===========================
USER REQUEST
===========================
{description}

===========================
EXTRA INSTRUCTIONS
===========================
{instructions}

Return ONLY the JSON object.
""".strip()


# -----------------------------
# MAIN GENERATOR
# -----------------------------
def generate_files(send_prompt_fn: Callable[[str], str], description: str, instructions: str = "") -> Dict[str, str]:
    prompt = _make_prompt(description, instructions)
    raw = send_prompt_fn(prompt)
    files = parse_llm_json_output(raw)

    # final validation
    for k in files.keys():
        if k.startswith('src/') or k.startswith('/'):
            raise ValueError(
                f"Returned paths must be relative to src/app/generated and must not start with 'src/' or '/'. Path was: {k}"
            )

    return files
