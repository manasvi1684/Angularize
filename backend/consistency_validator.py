# backend/consistency_validator.py
import re
from typing import List, Dict, Any

class ConsistencyValidator:
    MODEL_FILE_EXTENSIONS = [".model.ts", ".interface.ts", ".types.ts", ".type.ts", ".ts"]

    @staticmethod
    def validate_and_fix(files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        types_map = ConsistencyValidator._index_types(files)
        for f in files:
            if f["path"].endswith(".ts") or f["path"].endswith(".html"):
                ConsistencyValidator._scan_and_update(f, types_map)
        return files

    @staticmethod
    def _index_types(files: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
        type_map = {}
        interface_pattern = r"export\s+interface\s+(\w+)\s*{([^}]*)}"
        class_pattern = r"export\s+class\s+(\w+)\s*{([^}]*)}"
        type_pattern = r"export\s+type\s+(\w+)\s*=\s*{([^}]*)}"
        for file in files:
            path = file["path"]
            if not any(path.endswith(ext) for ext in ConsistencyValidator.MODEL_FILE_EXTENSIONS):
                continue
            content = file["content"]
            for pattern in [interface_pattern, class_pattern, type_pattern]:
                for m in re.finditer(pattern, content, flags=re.DOTALL):
                    name = m.group(1); body = m.group(2)
                    props = set(re.findall(r"(\w+)\s*[?]?\s*:", body))
                    type_map[name] = {"name": name, "path": path, "properties": props, "file_ref": file}
        return type_map

    @staticmethod
    def _scan_and_update(file_obj: Dict[str, Any], types: Dict[str, Dict[str, Any]]):
        content = file_obj["content"]
        typed_vars = {}
        for type_name in types:
            pattern = rf"(\w+)\s*:\s*{type_name}(\b|[\[\]\|\s])"
            for m in re.finditer(pattern, content):
                var_name = m.group(1)
                typed_vars[var_name] = type_name
        if file_obj["path"].endswith(".html"):
            html_usages = re.findall(r"\b(\w+)\.(\w+)", content)
        else:
            html_usages = []
        for var_name, type_name in typed_vars.items():
            ts_usages = re.findall(rf"{var_name}\.(\w+)", content)
            for prop in ts_usages:
                ConsistencyValidator._add_missing_property(types, type_name, prop, file_obj["path"])
        for instance, prop in html_usages:
            if instance in typed_vars:
                ConsistencyValidator._add_missing_property(types, typed_vars[instance], prop, file_obj["path"])

    @staticmethod
    def _add_missing_property(types_map: Dict[str, Dict[str, Any]], type_name: str, prop: str, source_file: str):
        if type_name not in types_map: return
        type_def = types_map[type_name]
        if prop in type_def["properties"]: return
        print(f"Adding missing property '{prop}' to '{type_name}' (found in {source_file})")
        type_def["properties"].add(prop)
        file_ref = type_def["file_ref"]
        content = file_ref["content"]
        pattern = r"(export\s+(?:interface|class|type)\s+" + re.escape(type_name) + r".*?{)([^}]*)}"
        def replacer(match):
            before = match.group(1); body = match.group(2)
            new_prop = f"\n  {prop}?: any;"
            return before + body + new_prop + "\n}"
        new_content = re.sub(pattern, replacer, content, flags=re.DOTALL, count=1)
        file_ref["content"] = new_content
