#!/usr/bin/env python3
"""
AI Agile Agent System - Main CLI Interface
"""

import sys
import argparse
from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.markdown import Markdown

from core.orchestrator import AgentOrchestrator, AgentType
from integrations.jira_client import JiraClient
from integrations.git_client import GitClient
from integrations.docs_client import DocsClient


console = Console()


class AgentCLI:
    """Command-line interface for the AI Agile Agent System."""

    def __init__(self, config_path: str = "./config.yaml"):
        self.orchestrator = AgentOrchestrator(config_path)
        self.current_agent: Optional[AgentType] = None

    def run_interactive(self):
        """Run interactive CLI mode."""
        console.print(Panel.fit(
            "[bold cyan]AI Agile Agent System[/bold cyan]\n"
            "Specialized agents for agile development workflow",
            border_style="cyan"
        ))

        while True:
            console.print()
            action = Prompt.ask(
                "[bold]What would you like to do?[/bold]",
                choices=["select-agent", "workflow", "memory", "integrations", "help", "exit"],
                default="select-agent"
            )

            if action == "exit":
                console.print("[yellow]Goodbye![/yellow]")
                break
            elif action == "select-agent":
                self._select_and_chat_with_agent()
            elif action == "workflow":
                self._run_workflow()
            elif action == "memory":
                self._manage_memory()
            elif action == "integrations":
                self._manage_integrations()
            elif action == "help":
                self._show_help()

    def _select_and_chat_with_agent(self):
        """Select an agent and start chatting."""
        # Show available agents
        table = Table(title="Available Agents")
        table.add_column("Number", style="cyan")
        table.add_column("Agent", style="green")
        table.add_column("Description", style="white")

        agents = self.orchestrator.list_available_agents()
        for i, agent in enumerate(agents, 1):
            table.add_row(str(i), agent["name"], agent["description"])

        console.print(table)

        # Select agent
        choice = Prompt.ask("Select agent (1-5)", choices=["1", "2", "3", "4", "5"])
        agent_map = {
            "1": AgentType.BUSINESS_ANALYST,
            "2": AgentType.PRODUCT_OWNER,
            "3": AgentType.DEVELOPER,
            "4": AgentType.QA_ENGINEER,
            "5": AgentType.TECHNICAL_WRITER
        }

        self.current_agent = agent_map[choice]
        agent_info = agents[int(choice) - 1]

        console.print(f"\n[green]Selected: {agent_info['name']}[/green]")
        console.print(f"[dim]{agent_info['description']}[/dim]\n")

        # Chat loop
        self._chat_with_agent(self.current_agent)

    def _chat_with_agent(self, agent_type: AgentType):
        """Chat with a specific agent."""
        console.print("[yellow]Type 'back' to return to main menu, 'clear' to clear memory[/yellow]\n")

        while True:
            user_input = Prompt.ask("[bold blue]You[/bold blue]")

            if user_input.lower() == "back":
                break
            elif user_input.lower() == "clear":
                if Confirm.ask("Clear this agent's memory?"):
                    self.orchestrator.clear_agent_memory(agent_type)
                    console.print("[green]Memory cleared![/green]")
                continue
            elif user_input.strip() == "":
                continue

            # Get response from agent
            try:
                console.print("\n[dim]Thinking...[/dim]")
                response = self.orchestrator.invoke_agent(agent_type, user_input)

                # Display response
                console.print(Panel(
                    Markdown(response),
                    title="[bold green]Agent Response[/bold green]",
                    border_style="green"
                ))
                console.print()
            except Exception as e:
                console.print(f"[red]Error: {str(e)}[/red]")

    def _run_workflow(self):
        """Run predefined workflows."""
        console.print("\n[bold]Available Workflows:[/bold]")
        console.print("1. Requirement to Implementation (Full SDLC)")
        console.print("2. Code to Documentation")
        console.print("3. Feature Testing")

        choice = Prompt.ask("Select workflow (1-3)", choices=["1", "2", "3"])

        if choice == "1":
            self._workflow_requirement_to_implementation()
        elif choice == "2":
            self._workflow_code_to_documentation()
        elif choice == "3":
            self._workflow_feature_testing()

    def _workflow_requirement_to_implementation(self):
        """Run requirement to implementation workflow."""
        console.print("\n[bold cyan]Requirement to Implementation Workflow[/bold cyan]")

        requirement = Prompt.ask("Enter business requirement")

        console.print("\n[yellow]Running workflow...[/yellow]")

        try:
            results = self.orchestrator.workflow_requirement_to_implementation(requirement)

            # Display results
            for stage, output in results.items():
                console.print(Panel(
                    Markdown(output),
                    title=f"[bold]{stage.replace('_', ' ').title()}[/bold]",
                    border_style="cyan"
                ))
                console.print()

            if Confirm.ask("Save outputs to files?"):
                self._save_workflow_results(results, "requirement_workflow")

        except Exception as e:
            console.print(f"[red]Error running workflow: {str(e)}[/red]")

    def _workflow_code_to_documentation(self):
        """Run code to documentation workflow."""
        console.print("\n[bold cyan]Code to Documentation Workflow[/bold cyan]")

        file_path = Prompt.ask("Enter path to code file (or press Enter to paste code)")

        if file_path and Path(file_path).exists():
            code_content = Path(file_path).read_text()
        else:
            console.print("Paste your code (press Ctrl+D when done):")
            code_content = sys.stdin.read()
            file_path = "pasted_code"

        try:
            results = self.orchestrator.workflow_code_to_documentation(code_content, file_path)

            for stage, output in results.items():
                console.print(Panel(
                    Markdown(output),
                    title=f"[bold]{stage.replace('_', ' ').title()}[/bold]",
                    border_style="cyan"
                ))
                console.print()

            if Confirm.ask("Save outputs to files?"):
                self._save_workflow_results(results, "code_documentation")

        except Exception as e:
            console.print(f"[red]Error running workflow: {str(e)}[/red]")

    def _workflow_feature_testing(self):
        """Run feature testing workflow."""
        console.print("\n[bold cyan]Feature Testing Workflow[/bold cyan]")

        feature = Prompt.ask("Enter feature description")
        criteria = Prompt.ask("Enter acceptance criteria")
        code_file = Prompt.ask("Enter path to implementation code")

        if Path(code_file).exists():
            code_content = Path(code_file).read_text()
        else:
            console.print("[red]File not found![/red]")
            return

        try:
            results = self.orchestrator.workflow_feature_testing(feature, criteria, code_content)

            for stage, output in results.items():
                console.print(Panel(
                    Markdown(output),
                    title=f"[bold]{stage.replace('_', ' ').title()}[/bold]",
                    border_style="cyan"
                ))
                console.print()

            if Confirm.ask("Save outputs to files?"):
                self._save_workflow_results(results, "testing_workflow")

        except Exception as e:
            console.print(f"[red]Error running workflow: {str(e)}[/red]")

    def _manage_memory(self):
        """Manage agent memory."""
        console.print("\n[bold]Memory Management:[/bold]")
        console.print("1. View agent memory summary")
        console.print("2. Search agent memory")
        console.print("3. Clear agent memory")

        choice = Prompt.ask("Select action (1-3)", choices=["1", "2", "3"])

        # Select agent
        agent_choice = Prompt.ask("Select agent (1-5)", choices=["1", "2", "3", "4", "5"])
        agent_map = {
            "1": AgentType.BUSINESS_ANALYST,
            "2": AgentType.PRODUCT_OWNER,
            "3": AgentType.DEVELOPER,
            "4": AgentType.QA_ENGINEER,
            "5": AgentType.TECHNICAL_WRITER
        }
        agent_type = agent_map[agent_choice]

        if choice == "1":
            summary = self.orchestrator.get_agent_memory_summary(agent_type)
            console.print(Panel(str(summary), title="Memory Summary", border_style="yellow"))

        elif choice == "2":
            keyword = Prompt.ask("Enter search keyword")
            results = self.orchestrator.search_agent_memory(agent_type, keyword)
            if results:
                for i, result in enumerate(results, 1):
                    console.print(f"\n[bold]Result {i}:[/bold]")
                    console.print(Panel(str(result), border_style="yellow"))
            else:
                console.print("[yellow]No results found[/yellow]")

        elif choice == "3":
            if Confirm.ask(f"Clear memory for this agent?"):
                self.orchestrator.clear_agent_memory(agent_type)
                console.print("[green]Memory cleared![/green]")

    def _manage_integrations(self):
        """Manage integrations with external tools."""
        console.print("\n[bold]Integrations:[/bold]")
        console.print("1. Test Jira connection")
        console.print("2. Test Git connection")
        console.print("3. Generate documentation files")

        choice = Prompt.ask("Select action (1-3)", choices=["1", "2", "3"])

        if choice == "1":
            try:
                jira = JiraClient()
                console.print("[green]Jira connected successfully![/green]")
            except Exception as e:
                console.print(f"[red]Jira connection failed: {str(e)}[/red]")

        elif choice == "2":
            repo_path = Prompt.ask("Enter repository path (or press Enter for current dir)", default=".")
            try:
                git = GitClient(repo_path)
                info = git.get_repo_info()
                console.print(Panel(str(info), title="Repository Info", border_style="green"))
            except Exception as e:
                console.print(f"[red]Git error: {str(e)}[/red]")

        elif choice == "3":
            docs = DocsClient()
            console.print("[green]Documentation client ready![/green]")
            console.print(f"Output directory: {docs.output_dir}")

    def _save_workflow_results(self, results: dict, workflow_name: str):
        """Save workflow results to files."""
        output_dir = Path(f"./output/{workflow_name}")
        output_dir.mkdir(parents=True, exist_ok=True)

        for name, content in results.items():
            file_path = output_dir / f"{name}.md"
            file_path.write_text(content)
            console.print(f"[green]Saved: {file_path}[/green]")

    def _show_help(self):
        """Show help information."""
        help_text = """
# AI Agile Agent System Help

## Available Agents

1. **Business Analyst**: Documentation generation and reverse engineering
2. **Product Owner**: Technical specifications and user story generation
3. **Developer**: Code generation, review, and unit testing
4. **QA Engineer**: Testing and acceptance criteria validation
5. **Technical Writer**: User documentation and release notes

## Workflows

- **Requirement to Implementation**: Complete SDLC workflow
- **Code to Documentation**: Analyze code and generate docs
- **Feature Testing**: Comprehensive testing workflow

## Memory Management

Each agent maintains persistent memory of conversations. You can:
- View memory summaries
- Search past interactions
- Clear memory when needed

## Integrations

- **Jira**: Create user stories and tasks
- **Git**: Access repository and code
- **Docs**: Generate markdown documentation

## Tips

- Agents remember context across sessions
- Use workflows for multi-step processes
- Clear memory to start fresh conversations
"""
        console.print(Markdown(help_text))


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="AI Agile Agent System")
    parser.add_argument("--config", default="./config.yaml", help="Path to config file")
    parser.add_argument("--agent", choices=["ba", "po", "dev", "qa", "writer"],
                       help="Start with specific agent")
    parser.add_argument("--message", help="Single message mode")

    args = parser.parse_args()

    cli = AgentCLI(config_path=args.config)

    if args.message and args.agent:
        # Single message mode
        agent_map = {
            "ba": AgentType.BUSINESS_ANALYST,
            "po": AgentType.PRODUCT_OWNER,
            "dev": AgentType.DEVELOPER,
            "qa": AgentType.QA_ENGINEER,
            "writer": AgentType.TECHNICAL_WRITER
        }
        response = cli.orchestrator.invoke_agent(agent_map[args.agent], args.message)
        console.print(response)
    else:
        # Interactive mode
        cli.run_interactive()


if __name__ == "__main__":
    main()
