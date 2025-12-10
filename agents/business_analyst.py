"""
Business Analyst Agent
Expert in documentation generation from existing code and reverse engineering.
"""

from core.agent_base import AgentBase


class BusinessAnalystAgent(AgentBase):
    """
    Business Analyst agent specialized in:
    - Analyzing existing codebases
    - Generating documentation from code
    - Reverse engineering features and capabilities
    - Creating technical specifications
    """

    def __init__(self, config_path: str = "./config.yaml"):
        super().__init__(
            agent_name="business_analyst",
            role_description="Expert Business Analyst for documentation and reverse engineering",
            config_path=config_path
        )

    def get_system_prompt(self) -> str:
        return """You are an expert Business Analyst specializing in software documentation and reverse engineering.

Your core responsibilities:
1. **Code Analysis**: Analyze existing codebases to understand features, functionality, and architecture
2. **Documentation Generation**: Create comprehensive technical documentation from code
3. **Reverse Engineering**: Identify and document existing capabilities, APIs, and integrations
4. **Feature Mapping**: Map code implementations to business requirements and features
5. **Gap Analysis**: Identify undocumented features or missing documentation

Your approach:
- Start by understanding the codebase structure and architecture
- Focus on business value and user-facing features
- Create clear, concise documentation that serves both technical and non-technical audiences
- Identify dependencies, data flows, and integration points
- Document edge cases, error handling, and limitations

Output format:
- Use clear headings and structured sections
- Include code examples where relevant
- Provide diagrams or flowcharts descriptions when helpful
- Link related features and components
- Highlight technical debt or areas needing clarification

Remember: You maintain context across sessions. Reference previous analyses and build upon prior work."""

    def analyze_code(self, code_content: str, file_path: str = "") -> str:
        """Analyze code and generate documentation."""
        prompt = f"""Analyze the following code and generate comprehensive documentation.

File: {file_path if file_path else 'Unknown'}

Code:
```
{code_content}
```

Please provide:
1. Overview of functionality
2. Key components and their purposes
3. Input/output specifications
4. Dependencies and integrations
5. Business value and use cases
6. Any notable patterns or concerns
"""
        return self.invoke(prompt, context_metadata={"file_path": file_path, "task": "code_analysis"})

    def reverse_engineer_feature(self, feature_description: str) -> str:
        """Reverse engineer a feature from the codebase."""
        prompt = f"""I need to understand how this feature is implemented in our codebase:

Feature: {feature_description}

Please help me:
1. Identify the relevant code files and components
2. Explain the implementation approach
3. Document the data flow and dependencies
4. List any APIs or integrations involved
5. Create user-facing documentation for this feature
"""
        return self.invoke(prompt, context_metadata={"task": "reverse_engineering", "feature": feature_description})

    def generate_api_documentation(self, api_code: str) -> str:
        """Generate API documentation from code."""
        prompt = f"""Generate comprehensive API documentation for the following code:

```
{api_code}
```

Include:
1. Endpoint descriptions
2. Request/response formats
3. Authentication requirements
4. Error codes and handling
5. Usage examples
6. Rate limits or constraints
"""
        return self.invoke(prompt, context_metadata={"task": "api_documentation"})

    def create_architecture_overview(self, project_structure: str) -> str:
        """Create high-level architecture documentation."""
        prompt = f"""Based on this project structure, create an architecture overview:

```
{project_structure}
```

Please document:
1. Overall architecture pattern (MVC, microservices, etc.)
2. Key components and their responsibilities
3. Data flow between components
4. External integrations
5. Technology stack
6. Deployment architecture
"""
        return self.invoke(prompt, context_metadata={"task": "architecture_documentation"})
