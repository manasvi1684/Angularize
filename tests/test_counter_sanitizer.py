import sys
import os
sys.path.append(os.getcwd())

from backend.post_generation_sanitizer import PostGenerationSanitizer

# Load the actual Counter files
counter_ts_path = "/Users/manasvigupta/Desktop/Angularize/Counter/src/app/app.component.ts"
counter_html_path = "/Users/manasvigupta/Desktop/Angularize/Counter/src/app/app.component.html"

with open(counter_ts_path, 'r') as f:
    ts_content = f.read()

with open(counter_html_path, 'r') as f:
    html_content = f.read()

generated_files = [
    {'path': 'src/app/app.component.ts', 'content': ts_content},
    {'path': 'src/app/app.component.html', 'content': html_content},
]

user_prompt = "Create a simple counter app"

print("🧪 Testing PostGenerationSanitizer on actual Counter files...")
print(f"\n📄 Original TS (line 10): {ts_content.splitlines()[9]}")
print(f"📄 Original HTML (line 4): {html_content.splitlines()[3]}")

try:
    sanitized = PostGenerationSanitizer.sanitize(generated_files, user_prompt)
    
    ts_sanitized = next(f['content'] for f in sanitized if 'app.component.ts' in f['path'])
    html_sanitized = next(f['content'] for f in sanitized if 'app.component.html' in f['path'])
    
    print(f"\n✅ Sanitizer completed successfully")
    print(f"📄 Sanitized TS (line 10): {ts_sanitized.splitlines()[9]}")
    print(f"📄 Sanitized HTML (line 4): {html_sanitized.splitlines()[3]}")
    
    if '.scss' in ts_sanitized:
        print("\n✅ .css was changed to .scss")
    else:
        print("\n❌ .css was NOT changed to .scss")
        
except Exception as e:
    print(f"\n❌ Sanitizer CRASHED: {e}")
    import traceback
    traceback.print_exc()
