import sys
import os
sys.path.append(os.getcwd())

from backend.compilation_validator import CompilationValidator

# Load Counter files
counter_ts_path = "/Users/manasvigupta/Desktop/Angularize/Counter/src/app/app.component.ts"
counter_html_path = "/Users/manasvigupta/Desktop/Angularize/Counter/src/app/app.component.html"

with open(counter_ts_path, 'r') as f:
    ts_content = f.read()

with open(counter_html_path, 'r') as f:
    html_content = f.read()

# Change .css to .scss in TS content (simulate what sanitizer does)
ts_content = ts_content.replace('.css', '.scss')

generated_files = [
    {'path': 'src/app/app.component.ts', 'content': ts_content},
    {'path': 'src/app/app.component.html', 'content': html_content},
    {'path': 'src/app/app.component.scss', 'content': '/* styles */'},
    {'path': 'src/main.ts', 'content': "import { bootstrapApplication } from '@angular/platform-browser';\nimport { AppComponent } from './app/app.component';\nbootstrapApplication(AppComponent);"},
]

print("🧪 Testing CompilationValidator on Counter files...")
print(f"Files to validate: {[f['path'] for f in generated_files]}")

result = CompilationValidator.validate_typescript(generated_files, "Counter")

print(f"\n📊 Validation Result:")
print(f"Valid: {result['valid']}")
print(f"Errors: {result['errors']}")
print(f"Error Files: {result['error_files']}")

if not result['valid'] and len(result['errors']) == 0:
    print("\n❌ BUG CONFIRMED: Compilation failed but no errors were captured!")
elif not result['valid']:
    print(f"\n✅ Errors detected correctly:")
    for error in result['errors']:
        print(f"   - {error}")
