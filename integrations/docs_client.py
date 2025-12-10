"""
Documentation tools integration module.
Supports markdown file generation and basic documentation management.
"""

import os
from typing import Optional, List, Dict, Any
from pathlib import Path
from datetime import datetime


class DocsClient:
    """Client for documentation generation and management."""

    def __init__(self, output_dir: str = "./docs", config: Optional[Dict[str, Any]] = None):
        """
        Initialize documentation client.

        Args:
            output_dir: Directory for documentation output
            config: Optional configuration dictionary
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.config = config or {}

    def create_markdown_doc(
        self,
        title: str,
        content: str,
        filename: Optional[str] = None,
        subdirectory: Optional[str] = None
    ) -> str:
        """
        Create a markdown documentation file.

        Args:
            title: Document title
            content: Markdown content
            filename: Optional filename (auto-generated from title if not provided)
            subdirectory: Optional subdirectory within output_dir

        Returns:
            Path to created file
        """
        # Generate filename from title if not provided
        if filename is None:
            filename = self._sanitize_filename(title) + ".md"

        # Determine output path
        if subdirectory:
            output_path = self.output_dir / subdirectory
            output_path.mkdir(parents=True, exist_ok=True)
        else:
            output_path = self.output_dir

        file_path = output_path / filename

        # Format document with title and metadata
        formatted_content = self._format_markdown_document(title, content)

        # Write file
        file_path.write_text(formatted_content, encoding='utf-8')

        return str(file_path)

    def update_markdown_doc(self, file_path: str, content: str, append: bool = False) -> bool:
        """
        Update an existing markdown document.

        Args:
            file_path: Path to the markdown file
            content: New content or content to append
            append: If True, append content. Otherwise, replace.

        Returns:
            True if successful
        """
        try:
            path = Path(file_path)

            if not path.exists():
                print(f"File not found: {file_path}")
                return False

            if append:
                existing_content = path.read_text(encoding='utf-8')
                new_content = existing_content + "\n\n" + content
            else:
                new_content = content

            path.write_text(new_content, encoding='utf-8')
            return True
        except Exception as e:
            print(f"Error updating document: {e}")
            return False

    def create_api_doc(
        self,
        api_name: str,
        endpoints: List[Dict[str, Any]],
        overview: str = ""
    ) -> str:
        """
        Create API documentation.

        Args:
            api_name: Name of the API
            endpoints: List of endpoint dictionaries
            overview: Optional API overview

        Returns:
            Path to created documentation
        """
        content = f"# {api_name} API Documentation\n\n"

        if overview:
            content += f"## Overview\n\n{overview}\n\n"

        content += "## Endpoints\n\n"

        for endpoint in endpoints:
            content += self._format_endpoint(endpoint)

        return self.create_markdown_doc(
            title=f"{api_name} API",
            content=content,
            subdirectory="api"
        )

    def _format_endpoint(self, endpoint: Dict[str, Any]) -> str:
        """Format an API endpoint for documentation."""
        doc = f"### {endpoint.get('name', 'Unnamed Endpoint')}\n\n"
        doc += f"`{endpoint.get('method', 'GET')} {endpoint.get('path', '/')}`\n\n"

        if endpoint.get('description'):
            doc += f"{endpoint['description']}\n\n"

        if endpoint.get('parameters'):
            doc += "**Parameters:**\n\n"
            doc += "| Name | Type | Required | Description |\n"
            doc += "|------|------|----------|-------------|\n"
            for param in endpoint['parameters']:
                doc += f"| {param.get('name', '')} | {param.get('type', '')} | "
                doc += f"{param.get('required', 'No')} | {param.get('description', '')} |\n"
            doc += "\n"

        if endpoint.get('request_example'):
            doc += "**Request Example:**\n\n```json\n"
            doc += f"{endpoint['request_example']}\n```\n\n"

        if endpoint.get('response_example'):
            doc += "**Response Example:**\n\n```json\n"
            doc += f"{endpoint['response_example']}\n```\n\n"

        doc += "---\n\n"
        return doc

    def create_release_notes(
        self,
        version: str,
        date: str,
        sections: Dict[str, List[str]]
    ) -> str:
        """
        Create release notes document.

        Args:
            version: Version number
            date: Release date
            sections: Dictionary of sections (e.g., {'New Features': [...], 'Bug Fixes': [...]})

        Returns:
            Path to created release notes
        """
        content = f"# Release {version}\n\n"
        content += f"**Release Date:** {date}\n\n"

        for section_title, items in sections.items():
            content += f"## {section_title}\n\n"
            for item in items:
                content += f"- {item}\n"
            content += "\n"

        return self.create_markdown_doc(
            title=f"Release {version}",
            content=content,
            filename=f"release-{version}.md",
            subdirectory="releases"
        )

    def create_user_guide(
        self,
        title: str,
        sections: List[Dict[str, str]]
    ) -> str:
        """
        Create user guide documentation.

        Args:
            title: Guide title
            sections: List of section dictionaries with 'heading' and 'content'

        Returns:
            Path to created guide
        """
        content = ""

        for section in sections:
            heading = section.get('heading', '')
            section_content = section.get('content', '')

            content += f"## {heading}\n\n{section_content}\n\n"

        return self.create_markdown_doc(
            title=title,
            content=content,
            subdirectory="guides"
        )

    def create_index(self, category: Optional[str] = None) -> str:
        """
        Create an index of all documentation files.

        Args:
            category: Optional category/subdirectory to index

        Returns:
            Path to created index file
        """
        if category:
            search_dir = self.output_dir / category
            index_title = f"{category.title()} Documentation Index"
        else:
            search_dir = self.output_dir
            index_title = "Documentation Index"

        if not search_dir.exists():
            return ""

        content = "# " + index_title + "\n\n"
        content += f"*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"

        # Group files by subdirectory
        files_by_dir: Dict[str, List[Path]] = {}

        for md_file in search_dir.rglob("*.md"):
            if md_file.name.lower() == "index.md":
                continue

            rel_dir = str(md_file.parent.relative_to(search_dir))
            if rel_dir == ".":
                rel_dir = "Root"

            if rel_dir not in files_by_dir:
                files_by_dir[rel_dir] = []
            files_by_dir[rel_dir].append(md_file)

        # Generate index content
        for dir_name in sorted(files_by_dir.keys()):
            content += f"## {dir_name}\n\n"
            for file_path in sorted(files_by_dir[dir_name]):
                rel_path = file_path.relative_to(search_dir)
                file_title = self._extract_title_from_file(file_path)
                content += f"- [{file_title}]({rel_path})\n"
            content += "\n"

        index_path = search_dir / "index.md"
        index_path.write_text(content, encoding='utf-8')

        return str(index_path)

    def _format_markdown_document(self, title: str, content: str) -> str:
        """Format a markdown document with metadata."""
        doc = f"# {title}\n\n"
        doc += f"*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
        doc += "---\n\n"
        doc += content
        return doc

    def _sanitize_filename(self, title: str) -> str:
        """Convert title to valid filename."""
        # Remove/replace invalid characters
        filename = title.lower()
        filename = filename.replace(" ", "-")
        filename = "".join(c for c in filename if c.isalnum() or c in ('-', '_'))
        return filename

    def _extract_title_from_file(self, file_path: Path) -> str:
        """Extract title from markdown file (first # heading)."""
        try:
            content = file_path.read_text(encoding='utf-8')
            for line in content.split('\n'):
                if line.startswith('# '):
                    return line[2:].strip()
            return file_path.stem
        except:
            return file_path.stem

    def organize_by_category(self, categories: Dict[str, List[str]]) -> Dict[str, List[str]]:
        """
        Organize documentation files into categories.

        Args:
            categories: Dictionary mapping category names to file patterns

        Returns:
            Dictionary mapping categories to list of file paths
        """
        from fnmatch import fnmatch

        result: Dict[str, List[str]] = {cat: [] for cat in categories.keys()}

        for md_file in self.output_dir.rglob("*.md"):
            rel_path = str(md_file.relative_to(self.output_dir))

            for category, patterns in categories.items():
                for pattern in patterns:
                    if fnmatch(rel_path, pattern):
                        result[category].append(str(md_file))
                        break

        return result

    def export_to_html(self, markdown_file: str, output_file: Optional[str] = None) -> Optional[str]:
        """
        Convert markdown to HTML (requires markdown library).

        Args:
            markdown_file: Path to markdown file
            output_file: Optional output HTML file path

        Returns:
            Path to HTML file if successful
        """
        try:
            import markdown

            md_path = Path(markdown_file)
            if not md_path.exists():
                print(f"Markdown file not found: {markdown_file}")
                return None

            md_content = md_path.read_text(encoding='utf-8')
            html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

            # Wrap in basic HTML structure
            full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{md_path.stem}</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
        code {{ background-color: #f4f4f4; padding: 2px 5px; border-radius: 3px; }}
        pre {{ background-color: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""

            if output_file is None:
                output_file = str(md_path.with_suffix('.html'))

            Path(output_file).write_text(full_html, encoding='utf-8')
            return output_file

        except ImportError:
            print("markdown library not installed. Install with: pip install markdown")
            return None
        except Exception as e:
            print(f"Error converting to HTML: {e}")
            return None
