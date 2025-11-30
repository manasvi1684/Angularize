import os
import re
from typing import List, Dict, Set, Tuple


class TemplateValidator:
    """Validates that all templateUrl and styleUrl references point to existing files"""
    
    @staticmethod
    def extract_template_references(ts_content: str) -> Dict[str, str]:
        """
        Extract templateUrl and styleUrl from a TypeScript component file.
        
        Returns:
            {
                'templateUrl': './component.html',
                'styleUrl': './component.scss'
            }
        """
        references = {}
        
        # Extract templateUrl
        template_match = re.search(r"templateUrl:\s*['\"]([^'\"]+)['\"]", ts_content)
        if template_match:
            references['templateUrl'] = template_match.group(1)
        
        # Extract styleUrl (singular)
        style_match = re.search(r"styleUrl:\s*['\"]([^'\"]+)['\"]", ts_content)
        if style_match:
            references['styleUrl'] = style_match.group(1)
        
        # Extract styleUrls (plural, array)
        style_urls_match = re.search(r"styleUrls:\s*\[([^\]]+)\]", ts_content)
        if style_urls_match:
            # Parse array of style URLs
            urls_str = style_urls_match.group(1)
            urls = re.findall(r"['\"]([^'\"]+)['\"]", urls_str)
            if urls:
                references['styleUrls'] = urls
        
        return references
    
    @staticmethod
    def resolve_template_path(component_file: str, template_ref: str) -> str:
        """
        Resolve a template/style reference to an absolute file path.
        
        Args:
            component_file: Path to the component .ts file
            template_ref: The template reference (e.g., './component.html')
        
        Returns:
            Absolute file path
        """
        component_dir = os.path.dirname(component_file)
        resolved = os.path.normpath(os.path.join(component_dir, template_ref))
        return resolved
    
    @staticmethod
    def validate_templates(generated_files: List[Dict]) -> Dict:
        """
        Check if all templateUrl and styleUrl references point to existing files.
        
        Args:
            generated_files: List of dicts with 'path' and 'content' keys
        
        Returns:
            {
                'valid': bool,
                'missing_templates': {
                    'component_file': {
                        'templateUrl': 'missing/path.html',
                        'styleUrl': 'missing/path.scss'
                    }
                },
                'missing_files': ['path1.html', 'path2.scss']
            }
        """
        # Build set of all generated file paths
        file_paths = {f['path'] for f in generated_files}
        
        missing_templates = {}
        missing_files = set()
        
        for file_data in generated_files:
            file_path = file_data['path']
            
            # Only check component TypeScript files
            if not file_path.endswith('.component.ts'):
                continue
            
            content = file_data.get('content', '')
            references = TemplateValidator.extract_template_references(content)
            
            if not references:
                continue
            
            component_missing = {}
            
            # Check templateUrl
            if 'templateUrl' in references:
                template_ref = references['templateUrl']
                resolved = TemplateValidator.resolve_template_path(file_path, template_ref)
                
                if resolved not in file_paths:
                    component_missing['templateUrl'] = resolved
                    missing_files.add(resolved)
            
            # Check styleUrl (singular)
            if 'styleUrl' in references:
                style_ref = references['styleUrl']
                resolved = TemplateValidator.resolve_template_path(file_path, style_ref)
                
                if resolved not in file_paths:
                    component_missing['styleUrl'] = resolved
                    missing_files.add(resolved)
            
            # Check styleUrls (plural)
            if 'styleUrls' in references:
                for style_ref in references['styleUrls']:
                    resolved = TemplateValidator.resolve_template_path(file_path, style_ref)
                    
                    if resolved not in file_paths:
                        if 'styleUrls' not in component_missing:
                            component_missing['styleUrls'] = []
                        component_missing['styleUrls'].append(resolved)
                        missing_files.add(resolved)
            
            if component_missing:
                missing_templates[file_path] = component_missing
        
        return {
            'valid': len(missing_templates) == 0,
            'missing_templates': missing_templates,
            'missing_files': list(missing_files)
        }
    
    @staticmethod
    def extract_component_info(component_path: str) -> Dict:
        """
        Extract component information from its path.
        
        Returns:
            {
                'name': 'LoginComponent',
                'selector': 'app-login',
                'base_name': 'login'
            }
        """
        # Extract base name from path
        # e.g., 'src/app/login/login.component.ts' -> 'login'
        basename = os.path.basename(component_path)
        base_name = basename.replace('.component.ts', '')
        
        # Convert to PascalCase for component name
        name = ''.join(word.capitalize() for word in base_name.split('-'))
        name += 'Component'
        
        # Generate selector
        selector = f'app-{base_name}'
        
        return {
            'name': name,
            'selector': selector,
            'base_name': base_name
        }
    
    @staticmethod
    def generate_missing_template_content(file_path: str, component_path: str, user_prompt: str = "") -> str:
        """
        Generate content for a missing template or style file.
        
        Args:
            file_path: Path to the missing file
            component_path: Path to the component that references it
            user_prompt: Original user prompt for context
        
        Returns:
            Generated file content
        """
        component_info = TemplateValidator.extract_component_info(component_path)
        
        if file_path.endswith('.html'):
            # Generate HTML template
            return TemplateValidator._generate_html_template(component_info, user_prompt)
        elif file_path.endswith('.scss') or file_path.endswith('.css'):
            # Generate SCSS/CSS
            return TemplateValidator._generate_scss_template(component_info, user_prompt)
        
        return ""
    
    @staticmethod
    def _generate_html_template(component_info: Dict, user_prompt: str) -> str:
        """Generate a basic HTML template"""
        base_name = component_info['base_name']
        name = component_info['name']
        
        # Create a basic template structure
        return f"""<div class="{base_name}-container">
  <div class="{base_name}-content">
    <h1>{name.replace('Component', '')}</h1>
    <p>This is the {base_name} component.</p>
    
    <!-- Add your component content here -->
  </div>
</div>
"""
    
    @staticmethod
    def _generate_scss_template(component_info: Dict, user_prompt: str) -> str:
        """Generate a basic SCSS template"""
        base_name = component_info['base_name']
        
        return f""".{base_name}-container {{
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  padding: 2rem;
}}

.{base_name}-content {{
  max-width: 600px;
  width: 100%;
  padding: 2rem;
  background: var(--surface-color, #ffffff);
  border-radius: var(--border-radius, 12px);
  box-shadow: var(--shadow-lg, 0 10px 15px -3px rgba(0, 0, 0, 0.1));
}}

h1 {{
  margin-bottom: 1rem;
  color: var(--text-color, #1f2937);
  font-size: 2rem;
  font-weight: 600;
}}

p {{
  color: var(--text-muted, #6b7280);
  line-height: 1.6;
}}
"""
