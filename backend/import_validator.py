# backend/import_validator.py
import os
import re
from typing import List, Dict, Any

class ImportValidator:
    @staticmethod
    def validate_imports(files: List[Dict[str, Any]], root: str = "") -> Dict[str, Any]:
        missing_files = []
        existing = {p["path"].replace("\\", "/") for p in files if "path" in p}
        folder_paths = {os.path.dirname(p) for p in existing}
        for p in list(existing):
            if p.endswith("/index.ts"):
                folder_paths.add(os.path.dirname(p))
                existing.add(os.path.dirname(p))
        import_re = re.compile(r"import\s+[\s\S]*?from\s+['\"](.+?)['\"]", re.M)
        def resolve(base, imp):
            base_dir = os.path.dirname(base)
            resolved = os.path.normpath(os.path.join(base_dir, imp)).replace("\\", "/")
            return [resolved, resolved + ".ts", resolved + "/index.ts", resolved + ".d.ts"]
        for f in files:
            path = f.get("path", "")
            if not path.endswith(".ts"):
                continue
            content = f.get("content", "")
            for m in import_re.finditer(content):
                imp = m.group(1).strip()
                if not imp.startswith("."):
                    continue
                candidates = resolve(path, imp)
                found = any(c in existing for c in candidates)
                if not found:
                    for c in candidates:
                        folder = c if "." not in os.path.basename(c) else os.path.dirname(c)
                        if folder in folder_paths:
                            found = True
                            break
                if not found:
                    missing_files.append({"file": path, "import": imp, "tried": candidates})
        return {"valid": len(missing_files) == 0, "missing_files": missing_files}
