# Setup Guide

## Quick Start

Follow these steps to get the AI Agile Agent System up and running.

### 1. Install Python Dependencies

```bash
cd agent_scaffold
pip install -r requirements.txt
```

### 2. Configure AWS Bedrock Access

#### Check Your AWS Profile

The system is configured to use the `ClaudeCodeUnix` profile by default. Verify it exists:

```bash
aws configure list --profile ClaudeCodeUnix
```

You should see your AWS credentials and region (us-west-2).

#### Test Bedrock Access

Verify you can access Claude via Bedrock:

```bash
aws bedrock-runtime invoke-model \
  --model-id anthropic.claude-sonnet-4-5-v2:0 \
  --body '{"anthropic_version":"bedrock-2023-05-31","messages":[{"role":"user","content":"Hello"}],"max_tokens":100}' \
  --region us-west-2 \
  --profile ClaudeCodeUnix \
  response.json

cat response.json
```

If this works, you're all set! If not, you may need to:
1. Request Bedrock access in AWS Console
2. Enable Claude Sonnet 4.5 model in your region
3. Verify your IAM permissions

### 3. Create Required Directories

```bash
mkdir -p memory/sessions output docs
```

### 4. Configure the System (Optional)

Edit `config.yaml` to customize settings:

#### Basic Configuration

```yaml
bedrock:
  region: us-west-2
  model_id: anthropic.claude-sonnet-4-5-v2:0
  profile: ClaudeCodeUnix  # Change this if using a different profile
```

#### Memory Settings

```yaml
memory:
  storage_path: ./memory/sessions
  max_history_items: 50      # How many interactions to remember
  context_window: 10         # How many recent items to include in prompts
```

#### Enable Jira Integration (Optional)

```yaml
integrations:
  jira:
    enabled: true
    base_url: "https://your-domain.atlassian.net"
    email: "your-email@example.com"
    api_token: "your-jira-api-token"
    project_key: "PROJ"
```

To get a Jira API token:
1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Create API token
3. Copy and paste into config.yaml

### 5. Test the Installation

Run a quick test:

```bash
python main.py --agent dev --message "Write a hello world function in Python"
```

You should see a response from the Developer agent!

### 6. Start Using the System

#### Interactive Mode

```bash
python main.py
```

This starts the interactive CLI where you can:
- Select agents to chat with
- Run pre-built workflows
- Manage agent memory
- Test integrations

#### Quick Agent Access

Chat with specific agents directly:

```bash
# Business Analyst
python main.py --agent ba --message "Analyze this codebase structure"

# Product Owner
python main.py --agent po --message "Create a user story for authentication"

# Developer
python main.py --agent dev --message "Generate code for user login"

# QA Engineer
python main.py --agent qa --message "Create test cases for login feature"

# Technical Writer
python main.py --agent writer --message "Write release notes for version 2.0"
```

## Troubleshooting

### Problem: "Configuration file not found"

**Solution:** Make sure you're running commands from the `agent_scaffold` directory:
```bash
cd agent_scaffold
python main.py
```

### Problem: "AWS authentication failed"

**Solution:** Check your AWS credentials:
```bash
aws sts get-caller-identity --profile ClaudeCodeUnix
```

If this fails, reconfigure:
```bash
aws configure --profile ClaudeCodeUnix
```

### Problem: "Bedrock model not accessible"

**Solution:**
1. Go to AWS Console → Bedrock → Model access
2. Request access to Claude models
3. Wait for approval (usually instant for Sonnet models)

### Problem: "Module not found" errors

**Solution:** Reinstall dependencies:
```bash
pip install -r requirements.txt --upgrade
```

### Problem: Memory not persisting

**Solution:** Check directory permissions:
```bash
ls -la memory/sessions
```

Create directory if missing:
```bash
mkdir -p memory/sessions
chmod 755 memory/sessions
```

### Problem: "Jira integration failed"

**Solution:**
1. Verify Jira configuration in config.yaml
2. Test credentials manually:
```python
from integrations.jira_client import JiraClient
jira = JiraClient()
# Should connect without error
```

## Using with Different AWS Profiles

If you want to use a different AWS profile:

1. Edit `config.yaml`:
```yaml
bedrock:
  profile: YourProfileName
```

2. Or set environment variable:
```bash
export AWS_PROFILE=YourProfileName
python main.py
```

## Using Different AWS Regions

If Claude is available in a different region for you:

1. Edit `config.yaml`:
```yaml
bedrock:
  region: us-east-1  # or your preferred region
```

## Advanced Setup

### Using Virtual Environment (Recommended)

```bash
cd agent_scaffold
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Setting Up Git Integration

If you want to use Git integration with your repositories:

```bash
# Navigate to your project
cd /path/to/your/project

# Use the agent system from there
python /path/to/agent_scaffold/main.py
```

The Git client will automatically detect the repository.

### Running as a Service

To run the agent system as a background service, you could create a simple API wrapper:

```python
# api.py
from flask import Flask, request, jsonify
from core.orchestrator import AgentOrchestrator, AgentType

app = Flask(__name__)
orchestrator = AgentOrchestrator()

@app.route('/agent/<agent_type>', methods=['POST'])
def invoke_agent(agent_type):
    data = request.json
    agent = AgentType[agent_type.upper()]
    response = orchestrator.invoke_agent(agent, data['message'])
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(port=5000)
```

## Next Steps

1. **Read the README.md** for detailed usage examples
2. **Try the interactive mode** to explore agents
3. **Run a workflow** to see agents working together
4. **Customize agent prompts** in `agents/` directory
5. **Create custom workflows** in `core/orchestrator.py`

## Getting Help

If you encounter issues:
1. Check this setup guide
2. Review troubleshooting section
3. Verify AWS Bedrock access
4. Check log files in `memory/sessions/`

## Security Notes

- Never commit `config.yaml` with real credentials to version control
- Use environment variables for sensitive data in production
- Rotate Jira API tokens regularly
- Review agent outputs before using in production
- Be cautious with code generation - always review before executing

## Performance Tips

- Start with smaller `context_window` values (5-10) for faster responses
- Clear agent memory periodically to reduce context size
- Use single-message mode for simple queries
- Use workflows for complex multi-step processes

Enjoy using the AI Agile Agent System!
