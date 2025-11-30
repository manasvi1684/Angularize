import sys
import os
import re
sys.path.append(os.getcwd())

from backend.typescript_auto_fixer import TypeScriptAutoFixer

def test_autofixer():
    print("🧪 Testing TypeScriptAutoFixer...")
    
    # Sample content with missing property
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
    
    # Simulate TS2339 error
    errors = ["Property 'title' does not exist on type 'AppComponent'"]
    
    print(f"\n📄 Original Content:\n{content}")
    
    # DEBUG REGEX
    regex = r'export class \w+(?: implements [^{]+)?\s*\{'
    print(f"\n🔍 Testing Regex: {regex}")
    match = re.search(regex, content)
    if match:
        print(f"✅ Regex MATCHED: '{match.group(0)}'")
    else:
        print("❌ Regex DID NOT MATCH")
        # Try simpler regexes to find where it breaks
        if re.search(r'export class', content):
            print("   - 'export class' matched")
        if re.search(r'export class \w+', content):
            print("   - 'export class \w+' matched")
        if re.search(r'export class \w+\s*\{', content):
            print("   - 'export class \w+\s*\{' matched")
    
    # Run fixer
    fixed_content, fixes = TypeScriptAutoFixer.fix_file(content, file_path, errors)
    
    print("\n📊 Results:")
    if fixes:
        print(f"✅ Fixes applied: {fixes}")
        print(f"📄 Fixed Content:\n{fixed_content}")
    else:
        print("❌ No fixes applied (Expected failure)")

if __name__ == "__main__":
    test_autofixer()
