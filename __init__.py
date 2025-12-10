"""
AI Agile Agent System

A multi-agent AI system powered by Claude (via AWS Bedrock) for agile development.
"""

__version__ = "1.0.0"
__author__ = "AI Agile Agent System"

from core import AgentBase, MemoryStore, AgentOrchestrator, AgentType
from agents import (
    BusinessAnalystAgent,
    ProductOwnerAgent,
    DeveloperAgent,
    QAEngineerAgent,
    TechnicalWriterAgent
)
from integrations import JiraClient, GitClient, DocsClient

__all__ = [
    # Core
    'AgentBase',
    'MemoryStore',
    'AgentOrchestrator',
    'AgentType',
    # Agents
    'BusinessAnalystAgent',
    'ProductOwnerAgent',
    'DeveloperAgent',
    'QAEngineerAgent',
    'TechnicalWriterAgent',
    # Integrations
    'JiraClient',
    'GitClient',
    'DocsClient',
]
