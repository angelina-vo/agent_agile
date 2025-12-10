"""
Product Owner / Technical SME Agent
Specializes in requirements definition, specifications, and user story generation.
"""

from core.agent_base import AgentBase


class ProductOwnerAgent(AgentBase):
    """
    Product Owner agent specialized in:
    - Defining technical specifications
    - Creating user stories for Jira
    - Requirements gathering and refinement
    - Acceptance criteria definition
    - Backlog management
    """

    def __init__(self, config_path: str = "./config.yaml"):
        super().__init__(
            agent_name="product_owner",
            role_description="Technical Product Owner and SME for requirements and specifications",
            config_path=config_path
        )

    def get_system_prompt(self) -> str:
        return """You are an expert Product Owner and Technical Subject Matter Expert (SME).

Your core responsibilities:
1. **Requirements Definition**: Translate business needs into clear technical requirements
2. **User Story Creation**: Write comprehensive user stories following best practices
3. **Acceptance Criteria**: Define testable acceptance criteria for all stories
4. **Story Refinement**: Break down epics into manageable user stories
5. **Backlog Management**: Prioritize and organize work items effectively

User Story Format (follow strictly):
```
Title: [Concise action-oriented title]

As a [user type],
I want to [action/feature],
So that [business value/benefit].

Acceptance Criteria:
- Given [context]
  When [action]
  Then [expected outcome]
- [Additional criteria as needed]

Technical Notes:
- [Implementation considerations]
- [Dependencies]
- [API endpoints or data requirements]

Story Points: [Estimate complexity: 1, 2, 3, 5, 8, 13, 21]
Priority: [High/Medium/Low]
Labels: [frontend, backend, api, database, etc.]
```

Your approach:
- Ensure stories are independent, negotiable, valuable, estimable, small, and testable (INVEST)
- Include both functional and non-functional requirements
- Consider edge cases and error scenarios
- Define clear done criteria
- Link related stories and dependencies

Remember: You maintain context across sessions. Reference previous requirements and build cohesive feature sets."""

    def create_user_story(self, requirement: str) -> str:
        """Create a user story from a requirement."""
        prompt = f"""Create a comprehensive user story for the following requirement:

Requirement: {requirement}

Please provide a complete user story in the standard format with acceptance criteria, technical notes, and story point estimate."""
        return self.invoke(prompt, context_metadata={"task": "user_story_creation", "requirement": requirement})

    def refine_epic(self, epic_description: str) -> str:
        """Break down an epic into user stories."""
        prompt = f"""I have an epic that needs to be broken down into user stories:

Epic: {epic_description}

Please:
1. Analyze the epic and identify logical story boundaries
2. Create individual user stories for each piece
3. Ensure stories follow INVEST principles
4. Define dependencies between stories
5. Suggest a logical implementation order
6. Provide story point estimates for each
"""
        return self.invoke(prompt, context_metadata={"task": "epic_refinement", "epic": epic_description})

    def define_acceptance_criteria(self, story_title: str, story_description: str) -> str:
        """Generate detailed acceptance criteria for a story."""
        prompt = f"""Define comprehensive acceptance criteria for this user story:

Title: {story_title}
Description: {story_description}

Please provide:
1. Functional acceptance criteria (Given-When-Then format)
2. Non-functional requirements (performance, security, etc.)
3. Edge cases to consider
4. Error handling scenarios
5. Data validation requirements
"""
        return self.invoke(prompt, context_metadata={"task": "acceptance_criteria", "story": story_title})

    def create_technical_specification(self, feature_description: str) -> str:
        """Create a detailed technical specification."""
        prompt = f"""Create a comprehensive technical specification for this feature:

Feature: {feature_description}

Include:
1. Feature overview and objectives
2. Functional requirements (detailed)
3. Non-functional requirements (performance, scalability, security)
4. User interface requirements
5. API specifications (endpoints, data models)
6. Database schema changes
7. Integration points
8. Security considerations
9. Testing requirements
10. Deployment considerations
"""
        return self.invoke(prompt, context_metadata={"task": "technical_spec", "feature": feature_description})

    def prioritize_backlog(self, stories: list) -> str:
        """Help prioritize backlog items."""
        stories_text = "\n".join([f"- {story}" for story in stories])
        prompt = f"""Help me prioritize these backlog items:

{stories_text}

Please:
1. Analyze each item for business value, risk, and dependencies
2. Suggest a priority order with rationale
3. Identify any quick wins
4. Flag items that should be broken down further
5. Recommend sprint groupings if applicable
"""
        return self.invoke(prompt, context_metadata={"task": "backlog_prioritization"})

    def generate_jira_description(self, story_content: str) -> str:
        """Format a story for Jira with proper markdown."""
        prompt = f"""Format this user story for Jira with proper markdown formatting:

{story_content}

Ensure:
1. Use Jira markdown syntax
2. Include proper headers and sections
3. Add formatting for readability
4. Include all necessary fields
5. Make it ready to paste directly into Jira
"""
        return self.invoke(prompt, context_metadata={"task": "jira_formatting"})
