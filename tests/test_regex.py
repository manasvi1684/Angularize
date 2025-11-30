import re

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

property_name = "title"

# Test the regex that checks if property exists
pattern = rf'\b{property_name}\b\s*[:=]'
print(f"Testing pattern: {pattern}")
print(f"Content:\n{content}")

match = re.search(pattern, content)
if match:
    print(f"\n❌ FALSE POSITIVE: Pattern matched '{match.group(0)}'")
    print(f"   This is why the fixer thinks 'title' already exists!")
else:
    print(f"\n✅ Pattern did NOT match (correct behavior)")
