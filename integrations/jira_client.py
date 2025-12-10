"""
Jira integration module for creating and managing user stories and issues.
"""

from typing import Optional, Dict, Any, List
from jira import JIRA
import yaml
from pathlib import Path


class JiraClient:
    """Client for interacting with Jira API."""

    def __init__(self, config_path: str = "./config.yaml"):
        self.config = self._load_config(config_path)
        jira_config = self.config.get("integrations", {}).get("jira", {})

        if not jira_config.get("enabled", False):
            raise ValueError("Jira integration is not enabled in config.yaml")

        self.base_url = jira_config.get("base_url")
        self.email = jira_config.get("email")
        self.api_token = jira_config.get("api_token")
        self.project_key = jira_config.get("project_key")

        if not all([self.base_url, self.email, self.api_token, self.project_key]):
            raise ValueError(
                "Missing Jira configuration. Please set base_url, email, "
                "api_token, and project_key in config.yaml"
            )

        self.jira = JIRA(
            server=self.base_url,
            basic_auth=(self.email, self.api_token)
        )

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        path = Path(config_path)
        if not path.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_path}")

        with open(path, 'r') as f:
            return yaml.safe_load(f)

    def create_user_story(
        self,
        title: str,
        description: str,
        story_points: Optional[int] = None,
        priority: str = "Medium",
        labels: Optional[List[str]] = None,
        assignee: Optional[str] = None
    ) -> str:
        """
        Create a user story in Jira.

        Args:
            title: Story title
            description: Story description (supports Jira markdown)
            story_points: Story point estimate
            priority: Priority level (Highest, High, Medium, Low, Lowest)
            labels: List of labels to add
            assignee: Username of assignee

        Returns:
            Issue key of created story (e.g., PROJ-123)
        """
        issue_dict = {
            'project': {'key': self.project_key},
            'summary': title,
            'description': description,
            'issuetype': {'name': 'Story'},
            'priority': {'name': priority}
        }

        if labels:
            issue_dict['labels'] = labels

        if assignee:
            issue_dict['assignee'] = {'name': assignee}

        new_issue = self.jira.create_issue(fields=issue_dict)

        # Add story points if provided (field name may vary by Jira instance)
        if story_points is not None:
            try:
                # Try common story point field names
                for field_name in ['customfield_10016', 'story_points']:
                    try:
                        new_issue.update(fields={field_name: story_points})
                        break
                    except:
                        continue
            except Exception as e:
                print(f"Warning: Could not set story points: {e}")

        return new_issue.key

    def create_epic(
        self,
        title: str,
        description: str,
        labels: Optional[List[str]] = None
    ) -> str:
        """
        Create an epic in Jira.

        Args:
            title: Epic title
            description: Epic description
            labels: List of labels

        Returns:
            Issue key of created epic
        """
        issue_dict = {
            'project': {'key': self.project_key},
            'summary': title,
            'description': description,
            'issuetype': {'name': 'Epic'}
        }

        if labels:
            issue_dict['labels'] = labels

        new_epic = self.jira.create_issue(fields=issue_dict)
        return new_epic.key

    def create_task(
        self,
        title: str,
        description: str,
        priority: str = "Medium",
        labels: Optional[List[str]] = None,
        parent: Optional[str] = None
    ) -> str:
        """
        Create a task in Jira.

        Args:
            title: Task title
            description: Task description
            priority: Priority level
            labels: List of labels
            parent: Parent issue key (for subtasks)

        Returns:
            Issue key of created task
        """
        issue_dict = {
            'project': {'key': self.project_key},
            'summary': title,
            'description': description,
            'issuetype': {'name': 'Task'},
            'priority': {'name': priority}
        }

        if labels:
            issue_dict['labels'] = labels

        if parent:
            issue_dict['parent'] = {'key': parent}

        new_task = self.jira.create_issue(fields=issue_dict)
        return new_task.key

    def update_issue(
        self,
        issue_key: str,
        fields: Dict[str, Any]
    ) -> bool:
        """
        Update an existing Jira issue.

        Args:
            issue_key: The issue key (e.g., PROJ-123)
            fields: Dictionary of fields to update

        Returns:
            True if successful
        """
        try:
            issue = self.jira.issue(issue_key)
            issue.update(fields=fields)
            return True
        except Exception as e:
            print(f"Error updating issue {issue_key}: {e}")
            return False

    def add_comment(self, issue_key: str, comment: str) -> bool:
        """
        Add a comment to an issue.

        Args:
            issue_key: The issue key
            comment: Comment text

        Returns:
            True if successful
        """
        try:
            self.jira.add_comment(issue_key, comment)
            return True
        except Exception as e:
            print(f"Error adding comment to {issue_key}: {e}")
            return False

    def get_issue(self, issue_key: str) -> Optional[Dict[str, Any]]:
        """
        Get issue details.

        Args:
            issue_key: The issue key

        Returns:
            Dictionary with issue details or None if not found
        """
        try:
            issue = self.jira.issue(issue_key)
            return {
                'key': issue.key,
                'summary': issue.fields.summary,
                'description': issue.fields.description,
                'status': issue.fields.status.name,
                'assignee': issue.fields.assignee.displayName if issue.fields.assignee else None,
                'priority': issue.fields.priority.name if issue.fields.priority else None,
                'labels': issue.fields.labels
            }
        except Exception as e:
            print(f"Error getting issue {issue_key}: {e}")
            return None

    def search_issues(self, jql: str, max_results: int = 50) -> List[Dict[str, Any]]:
        """
        Search for issues using JQL.

        Args:
            jql: JQL query string
            max_results: Maximum number of results

        Returns:
            List of issue dictionaries
        """
        try:
            issues = self.jira.search_issues(jql, maxResults=max_results)
            return [{
                'key': issue.key,
                'summary': issue.fields.summary,
                'status': issue.fields.status.name,
                'assignee': issue.fields.assignee.displayName if issue.fields.assignee else None
            } for issue in issues]
        except Exception as e:
            print(f"Error searching issues: {e}")
            return []

    def transition_issue(self, issue_key: str, transition_name: str) -> bool:
        """
        Transition an issue to a new status.

        Args:
            issue_key: The issue key
            transition_name: Name of the transition (e.g., "In Progress", "Done")

        Returns:
            True if successful
        """
        try:
            issue = self.jira.issue(issue_key)
            transitions = self.jira.transitions(issue)

            for t in transitions:
                if t['name'].lower() == transition_name.lower():
                    self.jira.transition_issue(issue, t['id'])
                    return True

            print(f"Transition '{transition_name}' not found for {issue_key}")
            return False
        except Exception as e:
            print(f"Error transitioning issue {issue_key}: {e}")
            return False
