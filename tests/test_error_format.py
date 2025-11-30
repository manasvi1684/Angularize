import sys
import os
sys.path.append(os.getcwd())

from backend.typescript_auto_fixer import TypeScriptAutoFixer

# Test with the EXACT error format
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

file_path = "src/app/app.component.ts"

# Test 1: Error WITHOUT TS code
errors1 = ["Property 'title' does not exist on type 'AppComponent'"]
print("🧪 Test 1: Error without TS code")
print(f"Error: {errors1[0]}")
fixed, fixes = TypeScriptAutoFixer.fix_file(content, file_path, errors1)
print(f"Result: {len(fixes)} fixes applied")
if fixes:
    print(f"Fixes: {fixes}")
print()

# Test 2: Error WITH TS2339 code
errors2 = ["TS2339: Property 'title' does not exist on type 'AppComponent'"]
print("🧪 Test 2: Error with TS2339 code")
print(f"Error: {errors2[0]}")
fixed, fixes = TypeScriptAutoFixer.fix_file(content, file_path, errors2)
print(f"Result: {len(fixes)} fixes applied")
if fixes:
    print(f"Fixes: {fixes}")
    print(f"\n📄 Fixed content:\n{fixed}")
