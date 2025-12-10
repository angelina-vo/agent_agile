"""
Memory persistence system for AI agents using JSON storage.
Provides session management and context retrieval.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Any, Optional
from pathlib import Path


class MemoryStore:
    """Manages persistent memory for agents using JSON files."""

    def __init__(self, storage_path: str = "./memory/sessions", max_history: int = 50):
        self.storage_path = Path(storage_path)
        self.max_history = max_history
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def _get_agent_file(self, agent_name: str) -> Path:
        """Get the JSON file path for a specific agent."""
        safe_name = agent_name.lower().replace(" ", "_")
        return self.storage_path / f"{safe_name}_memory.json"

    def _load_memory(self, agent_name: str) -> Dict[str, Any]:
        """Load memory from JSON file."""
        file_path = self._get_agent_file(agent_name)
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"sessions": [], "metadata": {}}

    def _save_memory(self, agent_name: str, data: Dict[str, Any]):
        """Save memory to JSON file."""
        file_path = self._get_agent_file(agent_name)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def add_interaction(
        self,
        agent_name: str,
        user_input: str,
        agent_response: str,
        context: Optional[Dict[str, Any]] = None
    ):
        """Add a new interaction to the agent's memory."""
        memory = self._load_memory(agent_name)

        interaction = {
            "timestamp": datetime.now().isoformat(),
            "user_input": user_input,
            "agent_response": agent_response,
            "context": context or {}
        }

        memory["sessions"].append(interaction)

        # Trim history if it exceeds max_history
        if len(memory["sessions"]) > self.max_history:
            memory["sessions"] = memory["sessions"][-self.max_history:]

        memory["metadata"]["last_updated"] = datetime.now().isoformat()
        memory["metadata"]["total_interactions"] = len(memory["sessions"])

        self._save_memory(agent_name, memory)

    def get_recent_context(
        self,
        agent_name: str,
        num_interactions: int = 10
    ) -> List[Dict[str, Any]]:
        """Retrieve recent interactions for context."""
        memory = self._load_memory(agent_name)
        sessions = memory.get("sessions", [])
        return sessions[-num_interactions:] if sessions else []

    def get_all_sessions(self, agent_name: str) -> List[Dict[str, Any]]:
        """Get all stored sessions for an agent."""
        memory = self._load_memory(agent_name)
        return memory.get("sessions", [])

    def search_context(
        self,
        agent_name: str,
        keyword: str,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """Search for interactions containing a keyword."""
        memory = self._load_memory(agent_name)
        sessions = memory.get("sessions", [])

        results = []
        for session in reversed(sessions):
            if (keyword.lower() in session["user_input"].lower() or
                keyword.lower() in session["agent_response"].lower()):
                results.append(session)
                if len(results) >= limit:
                    break

        return results

    def add_metadata(self, agent_name: str, key: str, value: Any):
        """Add custom metadata to agent memory."""
        memory = self._load_memory(agent_name)
        memory["metadata"][key] = value
        self._save_memory(agent_name, memory)

    def get_metadata(self, agent_name: str, key: str) -> Optional[Any]:
        """Retrieve custom metadata from agent memory."""
        memory = self._load_memory(agent_name)
        return memory.get("metadata", {}).get(key)

    def clear_memory(self, agent_name: str):
        """Clear all memory for a specific agent."""
        file_path = self._get_agent_file(agent_name)
        if file_path.exists():
            file_path.unlink()

    def format_context_for_prompt(
        self,
        agent_name: str,
        num_interactions: int = 5
    ) -> str:
        """Format recent context as a string for inclusion in prompts."""
        recent = self.get_recent_context(agent_name, num_interactions)

        if not recent:
            return "No previous context available."

        formatted = ["Previous conversation context:"]
        for i, interaction in enumerate(recent, 1):
            timestamp = interaction["timestamp"]
            user_msg = interaction["user_input"]
            agent_msg = interaction["agent_response"]

            formatted.append(f"\n--- Interaction {i} ({timestamp}) ---")
            formatted.append(f"User: {user_msg}")
            formatted.append(f"Agent: {agent_msg}")

            if interaction.get("context"):
                formatted.append(f"Context: {interaction['context']}")

        return "\n".join(formatted)
