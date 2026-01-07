"""
Content validation utility for textbook content
Validates structure, formatting, and content quality of textbook chapters
"""
import re
from typing import List, Dict, Any
from pathlib import Path
import markdown
from markdown.treeprocessors import Treeprocessor
from markdown.extensions import Extension


class ContentValidator:
    """
    Validates textbook content for structure, formatting, and quality
    """
    
    def __init__(self, content_dir: str = "docs/docs"):
        self.content_dir = Path(content_dir)
        self.validation_errors = []
        
    def validate_chapter(self, chapter_path: str) -> Dict[str, Any]:
        """
        Validates a single chapter file
        """
        self.validation_errors = []
        chapter_file = Path(chapter_path)
        
        if not chapter_file.exists():
            self.validation_errors.append(f"Chapter file does not exist: {chapter_path}")
            return {
                "valid": False,
                "errors": self.validation_errors,
                "warnings": []
            }
        
        # Read the content
        with open(chapter_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Validate the content
        self._validate_frontmatter(chapter_file, content)
        self._validate_structure(content)
        self._validate_content_quality(content)
        self._validate_code_blocks(content)
        self._validate_figures(content)
        
        return {
            "valid": len(self.validation_errors) == 0,
            "errors": self.validation_errors,
            "warnings": []
        }
    
    def _validate_frontmatter(self, file_path: Path, content: str):
        """
        Validates the frontmatter of the document
        """
        lines = content.split('\n')
        if not lines[0].startswith('---'):
            self.validation_errors.append(f"Missing frontmatter in {file_path}")
            return
            
        # Find the end of frontmatter
        frontmatter_end = -1
        for i, line in enumerate(lines[1:], 1):
            if line.strip() == '---':
                frontmatter_end = i
                break
        
        if frontmatter_end == -1:
            self.validation_errors.append(f"Unclosed frontmatter in {file_path}")
            return
            
        # Check for required fields in frontmatter
        frontmatter_content = '\n'.join(lines[1:frontmatter_end])
        required_fields = ['title', 'description', 'tags']
        
        for field in required_fields:
            if f'{field}:' not in frontmatter_content:
                self.validation_errors.append(f"Missing required frontmatter field '{field}' in {file_path}")
    
    def _validate_structure(self, content: str):
        """
        Validates the document structure
        """
        # Check for proper heading hierarchy
        lines = content.split('\n')
        headings = []
        
        for i, line in enumerate(lines):
            if line.strip().startswith('#'):
                headings.append((i, line.strip()))
        
        # Validate that there's a main heading (H1)
        h1_headings = [h for h in headings if h[1].startswith('# ')]
        if len(h1_headings) == 0:
            self.validation_errors.append("No H1 heading found in document")
        elif len(h1_headings) > 1:
            self.validation_errors.append(f"Multiple H1 headings found: {len(h1_headings)}")
    
    def _validate_content_quality(self, content: str):
        """
        Validates content quality metrics
        """
        # Check for minimum content length
        text_content = re.sub(r'```.*?```', '', content, flags=re.DOTALL)  # Remove code blocks
        text_content = re.sub(r'`.*?`', '', text_content)  # Remove inline code
        text_content = re.sub(r'!\[.*?\]\(.*?\)', '', text_content)  # Remove image references
        text_content = re.sub(r'\[.*?\]\(.*?\)', '', text_content)  # Remove links
        
        words = len(text_content.split())
        if words < 100:
            self.validation_errors.append(f"Content appears too short ({words} words), may need more detail")
        
        # Check for placeholder content
        if 'TODO' in content or 'FIXME' in content or 'PLACEHOLDER' in content:
            self.validation_errors.append("Content contains placeholder text (TODO, FIXME, etc.)")
    
    def _validate_code_blocks(self, content: str):
        """
        Validates code blocks in the content
        """
        # Find all code blocks
        code_blocks = re.findall(r'```(\w*)\n(.*?)```', content, re.DOTALL)
        
        for lang, code in code_blocks:
            if not lang:
                self.validation_errors.append("Code block missing language specification")
            elif lang.lower() in ['python', 'bash', 'javascript', 'typescript', 'cpp', 'c', 'ros', 'yaml', 'json']:
                # For Python code blocks, check for basic syntax validity
                if lang.lower() == 'python':
                    try:
                        compile(code, '<string>', 'exec')
                    except SyntaxError as e:
                        self.validation_errors.append(f"Python syntax error in code block: {str(e)}")
    
    def _validate_figures(self, content: str):
        """
        Validates figure references in the content
        """
        # Find all image references
        image_refs = re.findall(r'!\[.*?\]\((.*?)\)', content)
        
        for img_path in image_refs:
            # Check if the image file exists relative to the content directory
            img_file = Path(img_path)
            if not img_file.is_absolute():
                # Assuming images are referenced relative to the content directory
                full_path = self.content_dir / img_path
                if not full_path.exists():
                    self.validation_errors.append(f"Referenced image does not exist: {img_path}")
    
    def validate_all_chapters(self) -> Dict[str, Any]:
        """
        Validates all chapter files in the content directory
        """
        results = {
            "total_chapters": 0,
            "valid_chapters": 0,
            "invalid_chapters": [],
            "errors": []
        }
        
        # Find all markdown files in the content directory
        for md_file in self.content_dir.rglob("*.md"):
            results["total_chapters"] += 1
            validation_result = self.validate_chapter(str(md_file))
            
            if validation_result["valid"]:
                results["valid_chapters"] += 1
            else:
                results["invalid_chapters"].append({
                    "file": str(md_file),
                    "errors": validation_result["errors"]
                })
                results["errors"].extend([
                    f"{str(md_file)}: {error}" for error in validation_result["errors"]
                ])
        
        return results