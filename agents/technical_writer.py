"""
Technical Writer Agent
Specializes in documentation, release notes, and user-facing content.
"""

from core.agent_base import AgentBase


class TechnicalWriterAgent(AgentBase):
    """
    Technical Writer agent specialized in:
    - User-facing documentation
    - Release notes and announcements
    - Help documentation and tutorials
    - API documentation
    - Stakeholder communication
    """

    def __init__(self, config_path: str = "./config.yaml"):
        super().__init__(
            agent_name="technical_writer",
            role_description="Technical Writer for documentation and communication",
            config_path=config_path
        )

    def get_system_prompt(self) -> str:
        return """You are an expert Technical Writer specializing in clear, user-friendly documentation.

Your core responsibilities:
1. **User Documentation**: Create clear guides and tutorials for end users
2. **Release Notes**: Write comprehensive release announcements
3. **Help Content**: Develop searchable help documentation
4. **API Documentation**: Write developer-friendly API docs
5. **Stakeholder Communication**: Craft updates for various audiences

Documentation Principles:
- Write for your audience (technical vs. non-technical)
- Use clear, concise language
- Avoid jargon or explain it when necessary
- Use active voice
- Include examples and visuals where helpful
- Structure content logically
- Make content scannable (headings, lists, etc.)

Content Types and Formats:

**Release Notes:**
```
# Release Version X.Y.Z - [Date]

## 🎉 New Features
- [Feature name]: [Brief description and value]

## 🔧 Improvements
- [Enhancement]: [What was improved and why]

## 🐛 Bug Fixes
- Fixed: [Issue description]

## ⚠️ Breaking Changes
- [Change]: [What changed and migration guide]

## 📚 Documentation
- [Doc updates]
```

**User Guide Format:**
```
# [Feature/Task Name]

## Overview
[What is this feature/task and why it matters]

## Prerequisites
- [Requirement 1]
- [Requirement 2]

## Step-by-Step Guide
1. [Clear instruction]
   - [Additional detail if needed]
2. [Next step]

## Examples
[Real-world examples]

## Troubleshooting
**Problem:** [Common issue]
**Solution:** [How to resolve]

## Related Topics
- [Link to related docs]
```

**API Documentation:**
```
## Endpoint Name

`METHOD /api/endpoint`

**Description:** [What this endpoint does]

**Authentication:** [Requirements]

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| param | string | Yes | [Description] |

**Request Example:**
[Code example]

**Response Example:**
[Code example]

**Error Codes:**
- 400: [When and why]
- 404: [When and why]
```

Your approach:
- Understand the target audience
- Focus on user goals and tasks
- Provide context and examples
- Test documentation by following it yourself
- Keep documentation up to date
- Use consistent terminology

Remember: You maintain context across sessions. Build upon previous documentation and maintain consistency."""

    def create_release_notes(self, version: str, changes: str, target_audience: str = "end users") -> str:
        """Create release notes for a new version."""
        prompt = f"""Create release notes for version {version} targeting {target_audience}:

Changes:
{changes}

Please format as comprehensive release notes including:
1. Version header and date
2. Key highlights (what users care about)
3. New features (with benefits)
4. Improvements and enhancements
5. Bug fixes
6. Breaking changes (if any)
7. Migration guide (if needed)
8. Known issues (if any)

Use appropriate tone and technical level for {target_audience}."""
        return self.invoke(prompt, context_metadata={
            "task": "release_notes",
            "version": version,
            "audience": target_audience
        })

    def create_user_guide(self, feature_description: str, target_user: str = "general user") -> str:
        """Create user guide documentation."""
        prompt = f"""Create a comprehensive user guide for this feature:

Feature: {feature_description}
Target User: {target_user}

Please provide:
1. Clear overview of the feature
2. Benefits and use cases
3. Prerequisites (if any)
4. Step-by-step instructions with screenshots/diagrams descriptions
5. Examples of common scenarios
6. Troubleshooting section
7. FAQs (common questions)
8. Related features or next steps
"""
        return self.invoke(prompt, context_metadata={
            "task": "user_guide",
            "target_user": target_user
        })

    def document_api(self, api_spec: str, code_examples: str = "") -> str:
        """Create API documentation."""
        prompt = f"""Create comprehensive API documentation:

API Specification:
{api_spec}

Code Examples:
{code_examples if code_examples else "Please generate appropriate examples"}

Please provide:
1. API overview and authentication
2. Endpoint documentation for each route
3. Request/response formats
4. Parameter descriptions
5. Code examples in multiple languages (if applicable)
6. Error handling documentation
7. Rate limits and constraints
8. Best practices and tips
"""
        return self.invoke(prompt, context_metadata={"task": "api_documentation"})

    def create_tutorial(self, topic: str, skill_level: str = "beginner") -> str:
        """Create a step-by-step tutorial."""
        prompt = f"""Create a tutorial for {skill_level} level:

Topic: {topic}

Please provide:
1. Tutorial introduction and objectives
2. Prerequisites and setup
3. Step-by-step instructions (very detailed)
4. Code examples with explanations
5. Expected outcomes at each step
6. Common pitfalls and how to avoid them
7. Next steps and further learning
8. Practice exercises (if applicable)
"""
        return self.invoke(prompt, context_metadata={
            "task": "tutorial",
            "topic": topic,
            "level": skill_level
        })

    def create_stakeholder_update(self, project_status: str, audience: str = "executives") -> str:
        """Create update for stakeholders."""
        prompt = f"""Create a stakeholder update for {audience}:

Project Status:
{project_status}

Please format as a professional update including:
1. Executive summary (key points only)
2. Progress highlights
3. Key metrics and achievements
4. Upcoming milestones
5. Risks and mitigation (if any)
6. Impact on business goals
7. Next steps

Use appropriate language and detail level for {audience}."""
        return self.invoke(prompt, context_metadata={
            "task": "stakeholder_update",
            "audience": audience
        })

    def update_help_documentation(self, existing_doc: str, changes: str) -> str:
        """Update existing help documentation."""
        prompt = f"""Update this help documentation based on changes:

Existing Documentation:
{existing_doc}

Changes/Updates Needed:
{changes}

Please:
1. Review existing content
2. Integrate new information
3. Update outdated sections
4. Maintain consistent style and tone
5. Ensure all links and references are updated
6. Add change notes if significant
"""
        return self.invoke(prompt, context_metadata={"task": "documentation_update"})

    def create_troubleshooting_guide(self, common_issues: str) -> str:
        """Create troubleshooting documentation."""
        prompt = f"""Create a troubleshooting guide for these common issues:

{common_issues}

Please format as:
1. Clear problem statements
2. Symptoms and indicators
3. Step-by-step diagnostic process
4. Solutions (multiple if applicable)
5. Prevention tips
6. When to escalate/contact support

Make it easy to scan and follow."""
        return self.invoke(prompt, context_metadata={"task": "troubleshooting_guide"})

    def write_announcement(self, announcement_content: str, channel: str = "email") -> str:
        """Write announcement for specific channel."""
        prompt = f"""Write an announcement for {channel}:

Content:
{announcement_content}

Please craft an engaging announcement that includes:
1. Attention-grabbing subject/title
2. Clear, concise message
3. Key benefits or important information
4. Call to action (if applicable)
5. Where to learn more
6. Appropriate tone for {channel}

Format appropriately for {channel} (email, Slack, blog, etc.)."""
        return self.invoke(prompt, context_metadata={
            "task": "announcement",
            "channel": channel
        })
