import sys
import os
# Add current directory to path so we can import backend modules
sys.path.append(os.getcwd())

from backend.post_generation_sanitizer import PostGenerationSanitizer

def test_sanitizer():
    print("🧪 Testing PostGenerationSanitizer...")
    
    # Simulate a generated file list where app.component.html is MISSING
    # and app.component.ts references it.
    generated_files = [
        {
            'path': 'src/app/app.component.ts',
            'content': """
import { Component } from '@angular/core';
@Component({
  selector: 'app-root',
  standalone: true,
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent {}
"""
        },
        {
            'path': 'src/main.ts',
            'content': "console.log('main');"
        }
    ]
    
    user_prompt = "Create a test app"
    
    # Run sanitizer
    sanitized = PostGenerationSanitizer.sanitize(generated_files, user_prompt)
    
    # Check results
    file_paths = {f['path'] for f in sanitized}
    
    print("\n📊 Results:")
    print(f"Files: {file_paths}")
    
    # Check 1: Did it generate app.component.html?
    if 'src/app/app.component.html' in file_paths:
        print("✅ SUCCESS: app.component.html was generated.")
    else:
        print("❌ FAILURE: app.component.html is MISSING.")
        
    # Check 2: Did it fix .css to .scss?
    ts_content = next(f['content'] for f in sanitized if f['path'] == 'src/app/app.component.ts')
    if "styleUrl: './app.component.scss'" in ts_content:
        print("✅ SUCCESS: .css reference was changed to .scss")
    else:
        print(f"❌ FAILURE: .css reference was NOT fixed. Content:\n{ts_content}")

if __name__ == "__main__":
    test_sanitizer()
