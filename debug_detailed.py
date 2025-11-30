import sys
import os
import re
sys.path.append(os.getcwd())

# Manually replicate the _fix_missing_property logic with debug output
def debug_fix_missing_property(content: str, error: str, file_path: str):
    """Debug version of _fix_missing_property"""
    
    print("🔍 DEBUGGING _fix_missing_property")
    
    # Extract property name
    match = re.search(r"Property '(\w+)' does not exist", error)
    if not match:
        print("❌ Step 1 FAILED: Could not extract property name from error")
        return None
    
    property_name = match.group(1)
    print(f"✅ Step 1: Extracted property name: '{property_name}'")
    
    # Find class definition
    class_match = re.search(r'export class \w+(?: implements [^{]+)?\s*\{', content)
    if not class_match:
        print("❌ Step 2 FAILED: Could not find class definition")
        return None
    
    print(f"✅ Step 2: Found class definition: '{class_match.group(0)}'")
    class_start_index = class_match.end()
    print(f"   Class body starts at index: {class_start_index}")
    
    # Check if property already exists
    exists_pattern = rf'\b{property_name}\b\s*[:=]'
    if re.search(exists_pattern, content):
        print(f"❌ Step 3 FAILED: Property '{property_name}' already exists (matched pattern '{exists_pattern}')")
        return None
    
    print(f"✅ Step 3: Property '{property_name}' does NOT exist (good)")
    
    # Determine default value/type
    if property_name.startswith('is') or property_name.startswith('has'):
        prop_decl = f"\n  {property_name}: boolean = false;"
    elif property_name.startswith('update') or property_name.startswith('handle') or property_name.startswith('on'):
        prop_decl = f"\n  {property_name}(): void {{}}"
    else:
        prop_decl = f"\n  {property_name}: any;"
    
    print(f"✅ Step 4: Determined property declaration: '{prop_decl.strip()}'")
    
    # Insert property
    new_content = content[:class_start_index] + prop_decl + content[class_start_index:]
    
    print(f"✅ Step 5: Inserted property into class")
    print(f"\n📄 NEW CONTENT:\n{new_content}")
    
    return new_content, f"Added missing property '{property_name}' to class"

# Test
content = """
import { Component } from '@angular/core';

@Component({
  selector: 'app-root',
  template: '<div>{{ title }}</div>'
})
export class AppComponent {
  // title is missing
}
"""

error = "Property 'title' does not exist on type 'AppComponent'"
file_path = "src/app/app.component.ts"

result = debug_fix_missing_property(content, error, file_path)
if result:
    print("\n✅ SUCCESS: Function returned a result")
else:
    print("\n❌ FAILURE: Function returned None")
