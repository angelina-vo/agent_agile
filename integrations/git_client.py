"""
Git integration module for code repository operations.
"""

import os
from typing import Optional, List, Dict, Any
from pathlib import Path
import git
from git import Repo, GitCommandError


class GitClient:
    """Client for interacting with Git repositories."""

    def __init__(self, repo_path: Optional[str] = None):
        """
        Initialize Git client.

        Args:
            repo_path: Path to git repository. If None, uses current directory.
        """
        self.repo_path = Path(repo_path) if repo_path else Path.cwd()

        try:
            self.repo = Repo(self.repo_path, search_parent_directories=True)
        except git.InvalidGitRepositoryError:
            raise ValueError(f"Not a git repository: {self.repo_path}")

    def get_repo_info(self) -> Dict[str, Any]:
        """Get basic repository information."""
        return {
            "path": str(self.repo.working_dir),
            "current_branch": self.get_current_branch(),
            "remote_url": self.get_remote_url(),
            "is_dirty": self.repo.is_dirty(),
            "untracked_files": self.repo.untracked_files
        }

    def get_current_branch(self) -> str:
        """Get the name of the current branch."""
        return self.repo.active_branch.name

    def get_remote_url(self, remote_name: str = "origin") -> Optional[str]:
        """Get the URL of a remote."""
        try:
            return self.repo.remote(remote_name).url
        except ValueError:
            return None

    def list_branches(self, remote: bool = False) -> List[str]:
        """
        List all branches.

        Args:
            remote: If True, list remote branches instead of local

        Returns:
            List of branch names
        """
        if remote:
            branches = self.repo.remote().refs
        else:
            branches = self.repo.branches

        return [str(branch) for branch in branches]

    def create_branch(self, branch_name: str, checkout: bool = True) -> bool:
        """
        Create a new branch.

        Args:
            branch_name: Name of the new branch
            checkout: If True, checkout the new branch

        Returns:
            True if successful
        """
        try:
            new_branch = self.repo.create_head(branch_name)
            if checkout:
                new_branch.checkout()
            return True
        except Exception as e:
            print(f"Error creating branch: {e}")
            return False

    def checkout_branch(self, branch_name: str) -> bool:
        """
        Checkout an existing branch.

        Args:
            branch_name: Name of the branch to checkout

        Returns:
            True if successful
        """
        try:
            self.repo.git.checkout(branch_name)
            return True
        except GitCommandError as e:
            print(f"Error checking out branch: {e}")
            return False

    def get_diff(self, cached: bool = False) -> str:
        """
        Get diff of changes.

        Args:
            cached: If True, get staged changes. Otherwise, get unstaged changes.

        Returns:
            Diff as string
        """
        try:
            if cached:
                return self.repo.git.diff('--cached')
            return self.repo.git.diff()
        except GitCommandError as e:
            print(f"Error getting diff: {e}")
            return ""

    def get_file_content(self, file_path: str, branch: Optional[str] = None) -> Optional[str]:
        """
        Get content of a file from repository.

        Args:
            file_path: Path to file relative to repo root
            branch: Branch name. If None, uses current branch.

        Returns:
            File content as string or None if not found
        """
        try:
            if branch:
                return self.repo.git.show(f"{branch}:{file_path}")
            else:
                full_path = Path(self.repo.working_dir) / file_path
                if full_path.exists():
                    return full_path.read_text()
            return None
        except Exception as e:
            print(f"Error reading file: {e}")
            return None

    def list_files(self, pattern: Optional[str] = None, branch: Optional[str] = None) -> List[str]:
        """
        List files in repository.

        Args:
            pattern: Glob pattern to filter files (e.g., "*.py")
            branch: Branch name. If None, uses current working directory.

        Returns:
            List of file paths
        """
        try:
            if branch:
                files = self.repo.git.ls_tree('-r', '--name-only', branch).split('\n')
            else:
                files = [str(p.relative_to(self.repo.working_dir))
                        for p in Path(self.repo.working_dir).rglob('*')
                        if p.is_file() and '.git' not in str(p)]

            if pattern:
                from fnmatch import fnmatch
                files = [f for f in files if fnmatch(f, pattern)]

            return files
        except Exception as e:
            print(f"Error listing files: {e}")
            return []

    def get_commit_history(self, max_count: int = 10, file_path: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get commit history.

        Args:
            max_count: Maximum number of commits to return
            file_path: If provided, get history for specific file

        Returns:
            List of commit dictionaries
        """
        try:
            if file_path:
                commits = list(self.repo.iter_commits(paths=file_path, max_count=max_count))
            else:
                commits = list(self.repo.iter_commits(max_count=max_count))

            return [{
                'hash': commit.hexsha[:8],
                'author': str(commit.author),
                'date': commit.committed_datetime.isoformat(),
                'message': commit.message.strip()
            } for commit in commits]
        except Exception as e:
            print(f"Error getting commit history: {e}")
            return []

    def stage_files(self, file_paths: List[str]) -> bool:
        """
        Stage files for commit.

        Args:
            file_paths: List of file paths to stage

        Returns:
            True if successful
        """
        try:
            self.repo.index.add(file_paths)
            return True
        except Exception as e:
            print(f"Error staging files: {e}")
            return False

    def commit(self, message: str) -> Optional[str]:
        """
        Create a commit.

        Args:
            message: Commit message

        Returns:
            Commit hash if successful, None otherwise
        """
        try:
            commit = self.repo.index.commit(message)
            return commit.hexsha[:8]
        except Exception as e:
            print(f"Error committing: {e}")
            return None

    def push(self, remote: str = "origin", branch: Optional[str] = None) -> bool:
        """
        Push commits to remote.

        Args:
            remote: Remote name
            branch: Branch name. If None, uses current branch.

        Returns:
            True if successful
        """
        try:
            if branch is None:
                branch = self.get_current_branch()

            self.repo.remote(remote).push(branch)
            return True
        except Exception as e:
            print(f"Error pushing: {e}")
            return False

    def pull(self, remote: str = "origin", branch: Optional[str] = None) -> bool:
        """
        Pull changes from remote.

        Args:
            remote: Remote name
            branch: Branch name. If None, uses current branch.

        Returns:
            True if successful
        """
        try:
            if branch is None:
                branch = self.get_current_branch()

            self.repo.remote(remote).pull(branch)
            return True
        except Exception as e:
            print(f"Error pulling: {e}")
            return False

    def get_status(self) -> Dict[str, Any]:
        """
        Get repository status.

        Returns:
            Dictionary with status information
        """
        return {
            "branch": self.get_current_branch(),
            "is_dirty": self.repo.is_dirty(),
            "untracked_files": self.repo.untracked_files,
            "modified_files": [item.a_path for item in self.repo.index.diff(None)],
            "staged_files": [item.a_path for item in self.repo.index.diff("HEAD")]
        }

    def search_code(self, pattern: str, file_pattern: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for pattern in code.

        Args:
            pattern: Search pattern (regex)
            file_pattern: File pattern to search in (e.g., "*.py")

        Returns:
            List of matches with file, line number, and content
        """
        try:
            import re
            results = []
            files = self.list_files(pattern=file_pattern)

            for file_path in files:
                content = self.get_file_content(file_path)
                if content:
                    for line_num, line in enumerate(content.split('\n'), 1):
                        if re.search(pattern, line):
                            results.append({
                                'file': file_path,
                                'line': line_num,
                                'content': line.strip()
                            })

            return results
        except Exception as e:
            print(f"Error searching code: {e}")
            return []
