"""
Base agent class for AI Agile Agent System.
Provides core functionality for all specialized agents.
"""

import boto3
import yaml
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pathlib import Path

from core.memory import MemoryStore


class AgentBase(ABC):
    """Base class for all AI agents with Claude integration and memory."""

    def __init__(
        self,
        agent_name: str,
        role_description: str,
        config_path: str = "./config.yaml"
    ):
        self.agent_name = agent_name
        self.role_description = role_description
        self.config = self._load_config(config_path)

        # Initialize memory
        memory_config = self.config.get("memory", {})
        self.memory = MemoryStore(
            storage_path=memory_config.get("storage_path", "./memory/sessions"),
            max_history=memory_config.get("max_history_items", 50)
        )

        # Initialize Bedrock client
        bedrock_config = self.config.get("bedrock", {})
        session = boto3.Session(profile_name=bedrock_config.get("profile", "default"))
        self.bedrock_client = session.client(
            service_name='bedrock-runtime',
            region_name=bedrock_config.get("region", "us-west-2")
        )
        self.model_id = bedrock_config.get("model_id", "anthropic.claude-sonnet-4-5-v2:0")

        # Agent-specific configuration
        agent_config = self.config.get("agents", {}).get(
            agent_name.lower().replace(" ", "_"), {}
        )
        self.max_tokens = agent_config.get("max_tokens", 4096)

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        path = Path(config_path)
        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(path, 'r') as f:
            return yaml.safe_load(f)

    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        Return the system prompt for this agent.
        Must be implemented by each specialized agent.
        """
        pass

    def _build_messages(
        self,
        user_input: str,
        include_context: bool = True,
        num_context_items: int = 5
    ) -> List[Dict[str, str]]:
        """Build the message list for Claude API."""
        messages = []

        # Add context from memory if requested
        if include_context:
            context = self.memory.format_context_for_prompt(
                self.agent_name,
                num_context_items
            )
            if context != "No previous context available.":
                messages.append({
                    "role": "user",
                    "content": f"<context>\n{context}\n</context>"
                })
                messages.append({
                    "role": "assistant",
                    "content": "I've reviewed the previous context and I'm ready to continue our conversation."
                })

        # Add current user input
        messages.append({
            "role": "user",
            "content": user_input
        })

        return messages

    def invoke(
        self,
        user_input: str,
        include_context: bool = True,
        save_to_memory: bool = True,
        context_metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Invoke the agent with a user input.

        Args:
            user_input: The user's message/request
            include_context: Whether to include previous conversation context
            save_to_memory: Whether to save this interaction to memory
            context_metadata: Additional metadata to store with this interaction

        Returns:
            The agent's response
        """
        messages = self._build_messages(user_input, include_context)
        system_prompt = self.get_system_prompt()

        # Call Claude via Bedrock
        response = self.bedrock_client.converse(
            modelId=self.model_id,
            messages=messages,
            system=[{"text": system_prompt}],
            inferenceConfig={
                "maxTokens": self.max_tokens,
                "temperature": 0.7
            }
        )

        # Extract response text
        agent_response = response['output']['message']['content'][0]['text']

        # Save to memory if requested
        if save_to_memory:
            self.memory.add_interaction(
                agent_name=self.agent_name,
                user_input=user_input,
                agent_response=agent_response,
                context=context_metadata
            )

        return agent_response

    def get_memory_summary(self) -> Dict[str, Any]:
        """Get a summary of this agent's memory."""
        all_sessions = self.memory.get_all_sessions(self.agent_name)
        return {
            "agent_name": self.agent_name,
            "total_interactions": len(all_sessions),
            "recent_interactions": self.memory.get_recent_context(self.agent_name, 5)
        }

    def search_memory(self, keyword: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Search this agent's memory for specific keywords."""
        return self.memory.search_context(self.agent_name, keyword, limit)

    def clear_memory(self):
        """Clear all memory for this agent."""
        self.memory.clear_memory(self.agent_name)
