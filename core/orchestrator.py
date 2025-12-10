"""
Orchestrator for coordinating multiple AI agents.
"""

from typing import Dict, Any, Optional, List
from enum import Enum

from agents.business_analyst import BusinessAnalystAgent
from agents.product_owner import ProductOwnerAgent
from agents.developer import DeveloperAgent
from agents.qa_engineer import QAEngineerAgent
from agents.technical_writer import TechnicalWriterAgent


class AgentType(Enum):
    """Available agent types."""
    BUSINESS_ANALYST = "business_analyst"
    PRODUCT_OWNER = "product_owner"
    DEVELOPER = "developer"
    QA_ENGINEER = "qa_engineer"
    TECHNICAL_WRITER = "technical_writer"


class AgentOrchestrator:
    """Orchestrates multiple agents and manages their interactions."""

    def __init__(self, config_path: str = "./config.yaml"):
        """
        Initialize the orchestrator with all agents.

        Args:
            config_path: Path to configuration file
        """
        self.config_path = config_path
        self.agents: Dict[AgentType, Any] = {}

        # Initialize agents on demand (lazy loading)
        self._initialized_agents: set = set()

    def get_agent(self, agent_type: AgentType):
        """
        Get or initialize an agent.

        Args:
            agent_type: Type of agent to get

        Returns:
            Agent instance
        """
        if agent_type not in self._initialized_agents:
            if agent_type == AgentType.BUSINESS_ANALYST:
                self.agents[agent_type] = BusinessAnalystAgent(self.config_path)
            elif agent_type == AgentType.PRODUCT_OWNER:
                self.agents[agent_type] = ProductOwnerAgent(self.config_path)
            elif agent_type == AgentType.DEVELOPER:
                self.agents[agent_type] = DeveloperAgent(self.config_path)
            elif agent_type == AgentType.QA_ENGINEER:
                self.agents[agent_type] = QAEngineerAgent(self.config_path)
            elif agent_type == AgentType.TECHNICAL_WRITER:
                self.agents[agent_type] = TechnicalWriterAgent(self.config_path)

            self._initialized_agents.add(agent_type)

        return self.agents[agent_type]

    def invoke_agent(
        self,
        agent_type: AgentType,
        user_input: str,
        include_context: bool = True,
        save_to_memory: bool = True
    ) -> str:
        """
        Invoke a specific agent with user input.

        Args:
            agent_type: Type of agent to invoke
            user_input: User's message/request
            include_context: Whether to include conversation context
            save_to_memory: Whether to save to agent's memory

        Returns:
            Agent's response
        """
        agent = self.get_agent(agent_type)
        return agent.invoke(
            user_input=user_input,
            include_context=include_context,
            save_to_memory=save_to_memory
        )

    def get_agent_memory_summary(self, agent_type: AgentType) -> Dict[str, Any]:
        """
        Get memory summary for a specific agent.

        Args:
            agent_type: Type of agent

        Returns:
            Memory summary dictionary
        """
        agent = self.get_agent(agent_type)
        return agent.get_memory_summary()

    def search_agent_memory(
        self,
        agent_type: AgentType,
        keyword: str,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search an agent's memory.

        Args:
            agent_type: Type of agent
            keyword: Search keyword
            limit: Maximum results

        Returns:
            List of matching interactions
        """
        agent = self.get_agent(agent_type)
        return agent.search_memory(keyword, limit)

    def clear_agent_memory(self, agent_type: AgentType):
        """
        Clear memory for a specific agent.

        Args:
            agent_type: Type of agent
        """
        agent = self.get_agent(agent_type)
        agent.clear_memory()

    def workflow_requirement_to_implementation(
        self,
        requirement: str,
        repo_path: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Complete workflow from requirement to implementation.

        Args:
            requirement: Business requirement description
            repo_path: Optional path to git repository

        Returns:
            Dictionary with outputs from each stage
        """
        results = {}

        # Step 1: Product Owner creates user story
        print("Step 1: Creating user story...")
        po_agent = self.get_agent(AgentType.PRODUCT_OWNER)
        user_story = po_agent.create_user_story(requirement)
        results['user_story'] = user_story

        # Step 2: Developer implements the feature
        print("\nStep 2: Implementing feature...")
        dev_agent = self.get_agent(AgentType.DEVELOPER)
        implementation = dev_agent.implement_feature(user_story)
        results['implementation'] = implementation

        # Step 3: QA creates test plan
        print("\nStep 3: Creating test plan...")
        qa_agent = self.get_agent(AgentType.QA_ENGINEER)
        # Extract acceptance criteria from user story for testing
        test_plan = qa_agent.create_test_plan(requirement, user_story)
        results['test_plan'] = test_plan

        # Step 4: Technical Writer creates documentation
        print("\nStep 4: Creating user documentation...")
        writer_agent = self.get_agent(AgentType.TECHNICAL_WRITER)
        documentation = writer_agent.create_user_guide(requirement)
        results['documentation'] = documentation

        return results

    def workflow_code_to_documentation(
        self,
        code_content: str,
        file_path: str = ""
    ) -> Dict[str, str]:
        """
        Workflow for analyzing code and creating documentation.

        Args:
            code_content: Source code to analyze
            file_path: Path to the code file

        Returns:
            Dictionary with analysis and documentation
        """
        results = {}

        # Step 1: Business Analyst analyzes code
        print("Step 1: Analyzing code...")
        ba_agent = self.get_agent(AgentType.BUSINESS_ANALYST)
        analysis = ba_agent.analyze_code(code_content, file_path)
        results['analysis'] = analysis

        # Step 2: Developer reviews code quality
        print("\nStep 2: Reviewing code quality...")
        dev_agent = self.get_agent(AgentType.DEVELOPER)
        review = dev_agent.review_code(code_content)
        results['code_review'] = review

        # Step 3: Technical Writer creates user-facing docs
        print("\nStep 3: Creating documentation...")
        writer_agent = self.get_agent(AgentType.TECHNICAL_WRITER)
        docs = writer_agent.invoke(
            f"Create user-facing documentation based on this code analysis:\n\n{analysis}"
        )
        results['documentation'] = docs

        return results

    def workflow_feature_testing(
        self,
        feature_description: str,
        acceptance_criteria: str,
        implementation_code: str
    ) -> Dict[str, str]:
        """
        Complete testing workflow for a feature.

        Args:
            feature_description: Description of the feature
            acceptance_criteria: Acceptance criteria
            implementation_code: Implemented code

        Returns:
            Dictionary with testing outputs
        """
        results = {}

        # Step 1: QA creates test cases
        print("Step 1: Creating test cases...")
        qa_agent = self.get_agent(AgentType.QA_ENGINEER)
        test_cases = qa_agent.generate_test_cases(feature_description, acceptance_criteria)
        results['test_cases'] = test_cases

        # Step 2: Developer creates unit tests
        print("\nStep 2: Creating unit tests...")
        dev_agent = self.get_agent(AgentType.DEVELOPER)
        unit_tests = dev_agent.create_unit_tests(implementation_code)
        results['unit_tests'] = unit_tests

        # Step 3: QA reviews testability
        print("\nStep 3: Reviewing code testability...")
        testability_review = qa_agent.review_code_for_testability(implementation_code)
        results['testability_review'] = testability_review

        return results

    def list_available_agents(self) -> List[Dict[str, str]]:
        """
        List all available agents with their descriptions.

        Returns:
            List of agent information dictionaries
        """
        return [
            {
                "type": "business_analyst",
                "name": "Business Analyst",
                "description": "Expert in documentation generation and reverse engineering"
            },
            {
                "type": "product_owner",
                "name": "Product Owner",
                "description": "Technical SME for specifications and user story generation"
            },
            {
                "type": "developer",
                "name": "Developer",
                "description": "Code generation, review, and unit testing"
            },
            {
                "type": "qa_engineer",
                "name": "QA Engineer",
                "description": "Testing, code improvements, and acceptance criteria"
            },
            {
                "type": "technical_writer",
                "name": "Technical Writer",
                "description": "Publishing features and updating help documents"
            }
        ]
