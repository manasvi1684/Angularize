# backend/typescript_auto_fixer.py
import re
from typing import Tuple, List

class TypeScriptAutoFixer:
    @staticmethod
    def fix_file(content: str, fpath: str, errors: List[str]) -> Tuple[str, List[str]]:
        fixes = []
        original = content
        # remove markdown fences
        if "```" in content:
            content = re.sub(r"```[a-zA-Z0-9]*\n?", "", content).replace("```", "")
            fixes.append("Removed markdown fences")
        # remove markdown headings
        new = re.sub(r"^#{1,6}\s.*$", "", content, flags=re.MULTILINE)
        if new != content:
            content = new
            fixes.append("Removed markdown headings")
        # dedup imports
        lines = content.splitlines()
        seen = set(); out=[]
        for ln in lines:
            s = ln.strip()
            if s.startswith("import "):
                if s in seen: continue
                seen.add(s)
            out.append(ln)
        content = "\n".join(out)
        # remove export default
        if "export default" in content:
            content = content.replace("export default", "export ")
            fixes.append("Removed export default")
        # ensure standalone true for components
        if "@Component" in content and "standalone:" not in content:
            content = re.sub(r"@Component\s*\(\{", "@Component({\n  standalone: true,", content)
            fixes.append("Added standalone: true")
        # convert .css to .scss in styleUrls/styleUrl
        if ".css" in content:
            content = re.sub(r"styleUrls?\s*:\s*\[?['\"](.+?)\.css['\"]\]?", lambda m: f"styleUrl: '{m.group(1)}.scss'", content)
            fixes.append("Converted css->scss")
        # normalize blank lines
        norm = re.sub(r"\n{3,}", "\n\n", content)
        if norm != content:
            content = norm; fixes.append("Normalized blank lines")
        if content.strip() == original.strip():
            return original, []
        return content, fixes
