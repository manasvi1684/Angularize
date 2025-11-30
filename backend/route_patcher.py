# backend/route_patcher.py

import os, re

ROUTES_FILE = os.path.join("src", "app", "app.routes.ts")

ROUTE_BLOCK_TEMPLATE = """
{
  path: '%(route_path)s',
  loadComponent: () =>
    import('./generated/pages/%(folder)s/%(folder)s.component')
      .then(m => m.%(class_name)s)
},
"""

def _to_class_name(component_folder: str) -> str:
    """
    Convert kebab-case folder names into PascalCase Angular component class names.

    Examples:
    - "task-manager" -> "TaskManagerComponent"
    - "resume-editor" -> "ResumeEditorComponent"
    - "dashboard" -> "DashboardComponent"
    """
    parts = component_folder.split("-")
    pascal = "".join(p.capitalize() for p in parts)
    return pascal + "Component"


def _route_exists(routes_text: str, route_path: str) -> bool:
    return f"path: '{route_path}'" in routes_text or f'path: "{route_path}"' in routes_text


def auto_patch_routes(frontend_root: str, generated_files: dict):
    # Collect page folders from generated files (supports both correct and incorrect LLM paths)
    page_folders = set()

    for rel_path in generated_files.keys():
        parts = rel_path.split("/")

        # Case 1: Correct path → pages/page-name/file
        if len(parts) >= 3 and parts[0] == "pages":
            page_folders.add(parts[1])

        # Case 2: Incorrect LLM path → generated/pages/page-name/file
        elif len(parts) >= 4 and parts[0] == "generated" and parts[1] == "pages":
            page_folders.add(parts[2])

    if not page_folders:
        return {"patched": [], "skipped": "No pages detected"}

    # Load the routes file
    routes_path = os.path.join(frontend_root, ROUTES_FILE)
    if not os.path.exists(routes_path):
        return {"patched": [], "error": f"{routes_path} not found"}

    with open(routes_path, "r", encoding="utf-8") as f:
        routes_text = f.read()

    patched_routes = []

    for folder in page_folders:
        route_path = folder.lower()
        class_name = _to_class_name(folder)

        if _route_exists(routes_text, route_path):
            continue

        block = ROUTE_BLOCK_TEMPLATE % {
            "route_path": route_path,
            "folder": folder,
            "class_name": class_name
        }

        new_routes_text = re.sub(
            r'\]\s*;?\s*$',
            block + "\n]",
            routes_text,
            count=1
        )

        if new_routes_text == routes_text:
            return {"error": "Could not patch routes.ts (pattern mismatch)"}

        routes_text = new_routes_text
        patched_routes.append(route_path)

    # Write updated routes file
    with open(routes_path, "w", encoding="utf-8") as f:
        f.write(routes_text)

    return {"patched": patched_routes}
