# AI Agile Agent System

A multi-agent AI system powered by Claude (via AWS Bedrock) designed to assist with the complete agile development lifecycle. Each agent specializes in a specific role and maintains persistent memory across sessions.

## Features

### Specialized Agents

1. **Business Analyst Agent**
   - Documentation generation from existing code
   - Reverse engineering features and capabilities
   - API documentation
   - Architecture analysis

2. **Product Owner Agent**
   - User story generation from requirements
   - Technical specifications
   - Acceptance criteria definition
   - Epic breakdown and backlog management

3. **Developer Agent**
   - Code generation and implementation
   - Code review and quality assessment
   - Unit test creation
   - Refactoring and debugging

4. **QA Engineer Agent**
   - Test plan creation
   - Test case generation
   - Acceptance criteria validation
   - Code testability review

5. **Technical Writer Agent**
   - User documentation
   - Release notes
   - API documentation
   - Stakeholder communication

### Key Capabilities

- **Persistent Memory**: Each agent remembers conversations across sessions
- **Integrated Workflows**: Pre-built workflows for common SDLC processes
- **Tool Integrations**: Jira, Git, and documentation generation
- **Interactive CLI**: Rich terminal interface for easy interaction

## Installation

### Prerequisites

- Python 3.8+
- AWS account with Bedrock access (Claude model enabled)
- AWS CLI configured with appropriate credentials

### Setup

1. **Install dependencies:**
```bash
cd agent_scaffold
pip install -r requirements.txt
```

2. **Configure AWS credentials:**

Ensure your AWS profile is configured. The default configuration uses the `ClaudeCodeUnix` profile in `us-west-2` region.

```bash
aws configure --profile ClaudeCodeUnix
```

3. **Configure the system:**

Edit `config.yaml` to customize settings:

```yaml
# AWS Bedrock Configuration
bedrock:
  region: us-west-2
  model_id: anthropic.claude-sonnet-4-5-v2:0
  profile: ClaudeCodeUnix

# Optional: Configure Jira integration
integrations:
  jira:
    enabled: true  # Set to true to enable
    base_url: "https://your-domain.atlassian.net"
    email: "your-email@example.com"
    api_token: "your-api-token"
    project_key: "PROJ"
```

4. **Create necessary directories:**
```bash
mkdir -p memory/sessions output docs
```

## Usage

### Interactive Mode

Start the CLI in interactive mode:

```bash
python main.py
```

This will present you with options to:
- Select and chat with individual agents
- Run pre-built workflows
- Manage agent memory
- Test integrations

### Single Message Mode

Send a single message to an agent:

```bash
python main.py --agent dev --message "Review this code for security issues"
```

Available agent shortcuts:
- `ba` - Business Analyst
- `po` - Product Owner
- `dev` - Developer
- `qa` - QA Engineer
- `writer` - Technical Writer

## Workflows

### 1. Requirement to Implementation

Complete SDLC workflow:
1. Product Owner creates user story
2. Developer implements feature
3. QA creates test plan
4. Technical Writer documents feature

```python
from core.orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator()
results = orchestrator.workflow_requirement_to_implementation(
    requirement="Add user authentication with OAuth"
)
```

### 2. Code to Documentation

Analyze existing code and generate documentation:

```python
results = orchestrator.workflow_code_to_documentation(
    code_content=code,
    file_path="src/auth.py"
)
```

### 3. Feature Testing

Complete testing workflow:

```python
results = orchestrator.workflow_feature_testing(
    feature_description="OAuth authentication",
    acceptance_criteria="Users can login with Google...",
    implementation_code=code
)
```

## Project Structure

```
agent_scaffold/
├── agents/                      # Specialized agent implementations
│   ├── business_analyst.py
│   ├── product_owner.py
│   ├── developer.py
│   ├── qa_engineer.py
│   └── technical_writer.py
├── core/                        # Core framework
│   ├── agent_base.py           # Base agent class
│   ├── memory.py               # Memory persistence
│   └── orchestrator.py         # Agent coordination
├── integrations/               # External tool integrations
│   ├── jira_client.py
│   ├── git_client.py
│   └── docs_client.py
├── memory/                     # Session storage
│   └── sessions/
├── output/                     # Workflow outputs
├── docs/                       # Generated documentation
├── config.yaml                 # Configuration file
├── requirements.txt
├── main.py                     # CLI interface
└── README.md
```

## Configuration

### Memory Settings

Control memory behavior in `config.yaml`:

```yaml
memory:
  storage_path: ./memory/sessions
  max_history_items: 50        # Max interactions to store
  context_window: 10           # Recent items to include in context
```

### Agent Configuration

Customize each agent's behavior:

```yaml
agents:
  developer:
    name: "Developer"
    description: "Code generation and review"
    max_tokens: 4096           # Max response length
```

## Integrations

### Jira Integration

Create user stories directly in Jira:

```python
from integrations.jira_client import JiraClient

jira = JiraClient()
issue_key = jira.create_user_story(
    title="Add user authentication",
    description="As a user, I want to...",
    story_points=5
)
```

### Git Integration

Analyze repository code:

```python
from integrations.git_client import GitClient

git = GitClient("./my-repo")
files = git.list_files(pattern="*.py")
diff = git.get_diff()
```

### Documentation Generation

Generate markdown documentation:

```python
from integrations.docs_client import DocsClient

docs = DocsClient(output_dir="./docs")
docs.create_user_guide(
    title="Authentication Guide",
    sections=[...]
)
```

## Memory Management

Each agent maintains persistent memory using JSON storage:

- **View memory**: Check what an agent remembers
- **Search memory**: Find specific past interactions
- **Clear memory**: Start fresh when needed

```python
# Get memory summary
summary = orchestrator.get_agent_memory_summary(AgentType.DEVELOPER)

# Search for specific topics
results = orchestrator.search_agent_memory(
    AgentType.DEVELOPER,
    keyword="authentication"
)

# Clear memory
orchestrator.clear_agent_memory(AgentType.DEVELOPER)
```

## Examples

### Example 1: Generate User Story

```python
from core.orchestrator import AgentOrchestrator, AgentType

orchestrator = AgentOrchestrator()

response = orchestrator.invoke_agent(
    AgentType.PRODUCT_OWNER,
    "Create a user story for implementing two-factor authentication"
)
print(response)
```

### Example 2: Code Review

```python
code = """
def login(username, password):
    user = db.query(f"SELECT * FROM users WHERE username='{username}'")
    if user and user.password == password:
        return True
    return False
"""

response = orchestrator.invoke_agent(
    AgentType.DEVELOPER,
    f"Review this code for security issues:\n\n{code}"
)
print(response)
```

### Example 3: Create Test Cases

```python
response = orchestrator.invoke_agent(
    AgentType.QA_ENGINEER,
    "Generate test cases for a login feature with username and password"
)
print(response)
```

## Troubleshooting

### AWS Bedrock Connection Issues

1. Verify AWS credentials:
```bash
aws sts get-caller-identity --profile ClaudeCodeUnix
```

2. Check Bedrock model access:
```bash
aws bedrock list-foundation-models --region us-west-2 --profile ClaudeCodeUnix
```

3. Ensure Claude Sonnet 4.5 is enabled in your AWS account

### Memory Not Persisting

- Check that `memory/sessions/` directory exists and is writable
- Verify `save_to_memory=True` when calling agents
- Check file permissions

### Integration Errors

- **Jira**: Verify API token and base URL in config.yaml
- **Git**: Ensure you're in a valid git repository
- **Docs**: Check that output directory exists and is writable

## Advanced Usage

### Custom Workflows

Create your own workflows by chaining agents:

```python
from core.orchestrator import AgentOrchestrator, AgentType

orchestrator = AgentOrchestrator()

# Step 1: Analyze existing feature
ba = orchestrator.get_agent(AgentType.BUSINESS_ANALYST)
analysis = ba.analyze_code(existing_code)

# Step 2: Create enhancement specification
po = orchestrator.get_agent(AgentType.PRODUCT_OWNER)
spec = po.invoke(f"Create specification for enhancing this feature:\n{analysis}")

# Step 3: Implement enhancement
dev = orchestrator.get_agent(AgentType.DEVELOPER)
implementation = dev.implement_feature(spec)

# Step 4: Create tests
qa = orchestrator.get_agent(AgentType.QA_ENGINEER)
tests = qa.create_unit_tests(implementation)
```

### Direct Agent Access

Access agents directly for more control:

```python
from agents.developer import DeveloperAgent

dev_agent = DeveloperAgent(config_path="./config.yaml")

# Use specific methods
code = dev_agent.generate_code(
    specification="Create a function to validate email addresses",
    language="python"
)

unit_tests = dev_agent.create_unit_tests(code)
```

## Contributing

This is a scaffold for building AI agent systems. Feel free to:

- Add new specialized agents
- Create custom workflows
- Extend integrations
- Improve agent prompts

## License

MIT License - Feel free to use and modify for your needs.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review configuration settings
3. Verify AWS Bedrock access
4. Check agent memory files in `memory/sessions/`

## Future Enhancements

Potential additions:
- Web interface
- Slack/Teams integration
- CI/CD pipeline integration
- Vector database for semantic memory search
- Multi-agent collaboration workflows
- Custom agent creation via UI
