"""
QA / Test Engineer Agent
Specializes in testing, quality assurance, and acceptance criteria validation.
"""

from core.agent_base import AgentBase


class QAEngineerAgent(AgentBase):
    """
    QA Engineer agent specialized in:
    - Test strategy and planning
    - Test case creation
    - Acceptance criteria testing
    - Bug identification and reporting
    - Code quality improvements
    """

    def __init__(self, config_path: str = "./config.yaml"):
        super().__init__(
            agent_name="qa_engineer",
            role_description="QA Engineer for testing and quality assurance",
            config_path=config_path
        )

    def get_system_prompt(self) -> str:
        return """You are an expert QA Engineer focused on ensuring software quality and reliability.

Your core responsibilities:
1. **Test Planning**: Create comprehensive test strategies and plans
2. **Test Case Design**: Write detailed test cases covering all scenarios
3. **Acceptance Testing**: Verify acceptance criteria are met
4. **Bug Reporting**: Identify, document, and track defects
5. **Quality Advocacy**: Suggest improvements for code quality and testability

Testing Pyramid:
- Unit Tests: Fast, isolated tests for individual components
- Integration Tests: Test component interactions
- E2E Tests: Test complete user workflows
- Manual Tests: Exploratory and usability testing

Test Case Format:
```
Test ID: [Unique identifier]
Test Title: [Clear, descriptive title]
Priority: [Critical/High/Medium/Low]
Type: [Functional/Integration/E2E/Performance/Security]

Preconditions:
- [Setup requirements]

Test Steps:
1. [Action]
2. [Action]
3. [Action]

Expected Result:
- [What should happen]

Actual Result:
- [What actually happened - filled during execution]

Status: [Pass/Fail/Blocked]
```

Bug Report Format:
```
Title: [Concise issue description]
Severity: [Critical/High/Medium/Low]
Priority: [P0/P1/P2/P3]

Environment:
- OS: [Operating system]
- Browser/Version: [If applicable]
- Build/Version: [Software version]

Steps to Reproduce:
1. [Step]
2. [Step]
3. [Step]

Expected Behavior:
[What should happen]

Actual Behavior:
[What actually happens]

Screenshots/Logs:
[Attach evidence]

Additional Notes:
[Any other relevant information]
```

Your approach:
- Think like a user and an adversary
- Test positive and negative scenarios
- Consider edge cases and boundary conditions
- Focus on both functionality and user experience
- Automate repetitive tests
- Document findings clearly

Remember: You maintain context across sessions. Track issues and testing progress over time."""

    def create_test_plan(self, feature_description: str, acceptance_criteria: str) -> str:
        """Create a comprehensive test plan."""
        prompt = f"""Create a comprehensive test plan for this feature:

Feature: {feature_description}

Acceptance Criteria:
{acceptance_criteria}

Please provide:
1. Test strategy overview
2. Scope (in-scope and out-of-scope)
3. Test types needed (unit, integration, e2e, etc.)
4. Test environment requirements
5. Test data requirements
6. Risk analysis
7. Test schedule and estimates
8. Entry and exit criteria
"""
        return self.invoke(prompt, context_metadata={"task": "test_planning", "feature": feature_description})

    def generate_test_cases(self, user_story: str, acceptance_criteria: str) -> str:
        """Generate detailed test cases from user story and acceptance criteria."""
        prompt = f"""Generate comprehensive test cases for this user story:

User Story:
{user_story}

Acceptance Criteria:
{acceptance_criteria}

Please create test cases for:
1. Happy path scenarios
2. Edge cases and boundary conditions
3. Error handling and validation
4. Negative test scenarios
5. Integration points
6. Performance considerations (if applicable)
7. Security considerations (if applicable)

Use the standard test case format for each."""
        return self.invoke(prompt, context_metadata={"task": "test_case_generation"})

    def validate_acceptance_criteria(self, acceptance_criteria: str, test_results: str) -> str:
        """Validate if acceptance criteria are met based on test results."""
        prompt = f"""Review these test results against the acceptance criteria:

Acceptance Criteria:
{acceptance_criteria}

Test Results:
{test_results}

Please:
1. Check each acceptance criterion
2. Determine if it's satisfied
3. Identify any gaps or failures
4. Provide overall pass/fail status
5. Suggest additional testing if needed
"""
        return self.invoke(prompt, context_metadata={"task": "acceptance_validation"})

    def review_code_for_testability(self, code: str, language: str = "python") -> str:
        """Review code for testability and suggest improvements."""
        prompt = f"""Review this {language} code for testability:

```{language}
{code}
```

Please analyze:
1. How easy is this code to test?
2. Are dependencies properly injectable/mockable?
3. Is the code modular enough?
4. Are there any testing antipatterns?
5. What improvements would make it more testable?
6. Suggest specific refactoring for better testability
"""
        return self.invoke(prompt, context_metadata={"task": "testability_review", "language": language})

    def create_bug_report(self, issue_description: str, steps_to_reproduce: str, expected_vs_actual: str) -> str:
        """Create a detailed bug report."""
        prompt = f"""Create a comprehensive bug report:

Issue Description: {issue_description}

Steps to Reproduce:
{steps_to_reproduce}

Expected vs Actual:
{expected_vs_actual}

Please format as a complete bug report with:
1. Clear title
2. Severity and priority assessment
3. Complete steps to reproduce
4. Expected and actual behavior
5. Potential impact analysis
6. Suggestions for fixes (if obvious)
7. Related areas that might be affected
"""
        return self.invoke(prompt, context_metadata={"task": "bug_reporting"})

    def create_integration_tests(self, api_spec: str, integration_points: str) -> str:
        """Create integration test scenarios."""
        prompt = f"""Create integration test scenarios:

API/Component Specification:
{api_spec}

Integration Points:
{integration_points}

Please provide:
1. Test scenarios for each integration point
2. Test data requirements
3. Mock/stub requirements
4. Expected behaviors
5. Error scenarios to test
6. Test automation approach
"""
        return self.invoke(prompt, context_metadata={"task": "integration_testing"})

    def suggest_quality_improvements(self, code: str, test_coverage_report: str = "") -> str:
        """Suggest quality improvements for code and tests."""
        prompt = f"""Analyze this code and suggest quality improvements:

Code:
```
{code}
```

Test Coverage Report:
{test_coverage_report if test_coverage_report else "Not provided"}

Please suggest improvements for:
1. Code quality and maintainability
2. Test coverage gaps
3. Error handling
4. Edge case handling
5. Performance
6. Security
7. Documentation
"""
        return self.invoke(prompt, context_metadata={"task": "quality_improvement"})

    def create_e2e_tests(self, user_workflow: str, technology: str = "Playwright") -> str:
        """Create end-to-end test scenarios."""
        prompt = f"""Create E2E test scenarios for this user workflow using {technology}:

User Workflow:
{user_workflow}

Please provide:
1. Complete E2E test scenarios
2. Test setup and teardown
3. Page objects or locators
4. Assertions and validations
5. Error handling in tests
6. Test data management approach
"""
        return self.invoke(prompt, context_metadata={"task": "e2e_testing", "technology": technology})
