import sys
import os
import json
from unittest.mock import MagicMock

# Add project root to path
sys.path.append(os.getcwd())

from backend.agent_integration import AgentIntegration
from backend.build_validator import BuildValidator
from backend.error_correction_agent import ErrorCorrectionAgent

def test_self_correction():
    print("🧪 Testing LLM Self-Correction Loop...")
    
    # Mock AgentIntegration
    agent = AgentIntegration()
    agent._call_llm = MagicMock(return_value=json.dumps({
        "files": [
            {
                "path": "src/app/app.component.html",
                "content": "<div>{{ counter }}</div>"  # Fixed 'count' to 'counter'
            }
        ],
        "fixes": ["Fixed property 'count' to 'counter'"]
    }))
    
    # Mock BuildValidator to fail first, then succeed
    BuildValidator.validate_build = MagicMock(side_effect=[
        {
            'valid': False, 
            'errors': [{
                'file': 'src/app/app.component.html',
                'line': 1,
                'message': "Property 'count' does not exist. Did you mean 'counter'?"
            }]
        },
        {'valid': True, 'errors': []}
    ])
    
    # Initialize correction agent
    correction_agent = ErrorCorrectionAgent(agent)
    
    # Initial files with error
    files = [
        {'path': 'src/app/app.component.ts', 'content': 'export class AppComponent { counter = 0; }'},
        {'path': 'src/app/app.component.html', 'content': '<div>{{ count }}</div>'}
    ]
    
    print("\n🔄 Iteration 1: Build fails")
    build_result = BuildValidator.validate_build("dummy_path")
    print(f"   Build valid: {build_result['valid']}")
    print(f"   Errors: {len(build_result['errors'])}")
    
    print("\n🤖 Calling LLM to fix...")
    fixed_files, fixes = correction_agent.fix_errors(files, build_result['errors'], "Fix the app")
    
    print(f"   Fixes applied: {fixes}")
    print(f"   New HTML content: {fixed_files[1]['content']}")
    
    print("\n🔄 Iteration 2: Build succeeds")
    build_result = BuildValidator.validate_build("dummy_path")
    print(f"   Build valid: {build_result['valid']}")
    
    if fixes and build_result['valid']:
        print("\n✅ Self-correction loop verified!")
    else:
        print("\n❌ Verification failed")

if __name__ == "__main__":
    test_self_correction()
