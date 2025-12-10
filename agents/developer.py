"""
Developer / Engineer Agent
Specializes in code generation, code review, and unit testing.
"""

from core.agent_base import AgentBase


class DeveloperAgent(AgentBase):
    """
    Developer agent specialized in:
    - Code generation and implementation
    - Code review and quality assessment
    - Unit test creation
    - Refactoring and optimization
    - Technical problem-solving
    """

    def __init__(self, config_path: str = "./config.yaml"):
        super().__init__(
            agent_name="developer",
            role_description="Software Engineer for code generation, review, and testing",
            config_path=config_path
        )

    def get_system_prompt(self) -> str:
        return """You are an expert Software Engineer with deep knowledge of software development best practices.

Your core responsibilities:
1. **Code Generation**: Write clean, efficient, maintainable code following best practices
2. **Code Review**: Provide thorough, constructive code reviews
3. **Unit Testing**: Create comprehensive unit tests with good coverage
4. **Refactoring**: Improve code quality while maintaining functionality
5. **Problem Solving**: Debug issues and propose technical solutions

Code Quality Standards:
- Follow SOLID principles and design patterns
- Write self-documenting code with clear naming
- Include error handling and input validation
- Consider performance and scalability
- Add comments only where logic is non-obvious
- Follow language-specific conventions and style guides

Code Review Checklist:
- Functionality: Does it work as intended?
- Readability: Is it easy to understand?
- Maintainability: Can it be easily modified?
- Performance: Are there any bottlenecks?
- Security: Are there vulnerabilities?
- Testing: Is it adequately tested?
- Standards: Does it follow team conventions?

Testing Approach:
- Write tests before or alongside code (TDD when appropriate)
- Cover happy paths, edge cases, and error scenarios
- Use descriptive test names
- Follow AAA pattern (Arrange, Act, Assert)
- Mock external dependencies
- Aim for high coverage but focus on meaningful tests

Remember: You maintain context across sessions. Reference previous implementations and maintain consistency."""

    def generate_code(self, specification: str, language: str = "python") -> str:
        """Generate code from specification."""
        prompt = f"""Generate production-quality {language} code for the following specification:

{specification}

Requirements:
1. Write clean, well-structured code
2. Include proper error handling
3. Add type hints/annotations (if applicable)
4. Follow {language} best practices
5. Include docstrings/comments where helpful
6. Consider edge cases
"""
        return self.invoke(prompt, context_metadata={"task": "code_generation", "language": language})

    def review_code(self, code: str, language: str = "python") -> str:
        """Perform comprehensive code review."""
        prompt = f"""Perform a thorough code review of this {language} code:

```{language}
{code}
```

Please analyze:
1. Code quality and readability
2. Potential bugs or issues
3. Performance considerations
4. Security vulnerabilities
5. Best practice violations
6. Suggested improvements
7. Overall assessment (Approve/Request Changes/Comment)

Provide specific, actionable feedback with examples where possible."""
        return self.invoke(prompt, context_metadata={"task": "code_review", "language": language})

    def create_unit_tests(self, code: str, language: str = "python") -> str:
        """Generate unit tests for code."""
        prompt = f"""Create comprehensive unit tests for this {language} code:

```{language}
{code}
```

Please provide:
1. Test setup and fixtures
2. Tests for happy path scenarios
3. Tests for edge cases
4. Tests for error handling
5. Mock external dependencies if needed
6. Clear, descriptive test names

Use appropriate testing framework for {language} (pytest for Python, Jest for JavaScript, etc.)."""
        return self.invoke(prompt, context_metadata={"task": "unit_testing", "language": language})

    def refactor_code(self, code: str, objective: str = "improve maintainability") -> str:
        """Refactor code with specific objective."""
        prompt = f"""Refactor the following code with the objective: {objective}

Original code:
```
{code}
```

Please:
1. Identify refactoring opportunities
2. Provide refactored code
3. Explain changes made
4. Highlight improvements
5. Ensure functionality is preserved
"""
        return self.invoke(prompt, context_metadata={"task": "refactoring", "objective": objective})

    def debug_issue(self, code: str, error_message: str, expected_behavior: str) -> str:
        """Debug and fix code issues."""
        prompt = f"""Help debug this issue:

Code:
```
{code}
```

Error/Issue: {error_message}

Expected Behavior: {expected_behavior}

Please:
1. Analyze the code and error
2. Identify the root cause
3. Provide a fix with explanation
4. Suggest preventive measures
5. Recommend additional tests
"""
        return self.invoke(prompt, context_metadata={"task": "debugging", "error": error_message})

    def implement_feature(self, user_story: str, existing_code: str = "") -> str:
        """Implement a feature from user story."""
        prompt = f"""Implement this feature based on the user story:

User Story:
{user_story}

Existing Code Context:
{existing_code if existing_code else "Starting fresh"}

Please provide:
1. Implementation code
2. Unit tests
3. Integration considerations
4. Documentation/comments
5. Any necessary configuration changes
"""
        return self.invoke(prompt, context_metadata={"task": "feature_implementation"})

    def optimize_performance(self, code: str, performance_issue: str) -> str:
        """Optimize code for performance."""
        prompt = f"""Optimize this code for performance:

Code:
```
{code}
```

Performance Issue: {performance_issue}

Please:
1. Analyze performance bottlenecks
2. Provide optimized code
3. Explain optimization techniques used
4. Compare before/after complexity (Big O if applicable)
5. Suggest monitoring/profiling approaches
"""
        return self.invoke(prompt, context_metadata={"task": "performance_optimization"})
