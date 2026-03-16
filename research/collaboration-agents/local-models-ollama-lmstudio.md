# Using Local Models (Ollama, LM Studio) with Sub-agents

## Overview

You can use local models from **Ollama**, **LM Studio**, or **vLLM** for both the main agent and sub-agents. The collaborating-agents system inherits your model configuration, so any model available in pi is automatically available to sub-agents.

---

## 1. **Quick Setup: Ollama** (Simplest)

### Step 1: Install Ollama

```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows: Download from ollama.com and install

# Verify installation
ollama --version
```

### Step 2: Pull Your Model

```bash
# Popular coding models
ollama pull llama3.1:8b
ollama pull qwen2.5-coder:7b
ollama pull codellama:7b
ollama pull mistral:7b

# Larger models (if you have RAM)
ollama pull llama3.1:70b
```

### Step 3: Configure pi to Use Ollama

Create or edit `~/.pi/agent/models.json`:

```json
{
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "models": [
        { "id": "llama3.1:8b" },
        { "id": "qwen2.5-coder:7b" }
      ]
    }
  }
}
```

**Reload models:** Open `/model` in pi (Ctrl+L) - no restart needed!

### Step 4: Use with Sub-agents

Now you can use your local model for sub-agents:

```bash
# Spawn a scout using Ollama model
/subagent --models ollama/llama3.1:8b "Analyze project structure"

# Or create custom type with specific model
cat > ~/.pi/agents/scout-local.toml << 'EOF'
name = "scout-local"
description = "Fast scout using local Ollama model"
model = "ollama/qwen2.5-coder:7b"  # ← Your local model
reasoning = "low"

prompt = """You are a fast, read-only explorer..."""
EOF

/reload
/subagent scout-local "Find all .ts files"
```

---

## 2. **Quick Setup: LM Studio** (Desktop UI)

### Step 1: Install LM Studio

Download from [lmstudio.ai](https://lmstudio.ai) and install.

### Step 2: Start Local Server

1. Open LM Studio
2. Go to "Local Server" tab (left sidebar)
3. Load a model (download first from "Discover" tab if needed)
4. Click **"Start Server"** button
5. Note the URL (default: `http://localhost:1234/v1`)

### Step 3: Configure pi for LM Studio

Create or edit `~/.pi/agent/models.json`:

```json
{
  "providers": {
    "lmstudio": {
      "baseUrl": "http://localhost:1234/v1",
      "api": "openai-completions",
      "apiKey": "lm-studio",
      "models": [
        {
          "id": "mistral-7b-instruct-v0.2-q4_k_m.gguf",
          "name": "Mistral 7B (LM Studio)",
          "reasoning": false,
          "input": ["text"],
          "contextWindow": 32000,
          "maxTokens": 8192
        }
      ]
    }
  }
}
```

**Note:** The `id` should match the filename of your loaded model (without `.gguf` extension).

### Step 4: Use with Sub-agents

```bash
# Spawn subagent using LM Studio model
/subagent --models lmstudio/mistral-7b-instruct-v0.2-q4_k_m "Review code"

# Or create custom type
cat > ~/.pi/agents/scout-lm.toml << 'EOF'
name = "scout-lm"
description = "Fast scout using LM Studio"
model = "lmstudio/mistral-7b-instruct-v0.2-q4_k_m"
reasoning = "low"

prompt = """You are a fast, read-only explorer..."""
EOF

/reload
/subagent scout-lm "Find test files"
```

---

## 3. **Quick Setup: vLLM** (Advanced)

### Step 1: Install and Run vLLM Server

```bash
# Install vLLM
pip install vllm

# Start server with model
vllm serve meta-llama/Llama-3.2-3B-Instruct --port 8000

# Or with a local GGUF file
vllm serve ./path/to/model.gguf --port 8000
```

### Step 2: Configure pi for vLLM

```json
{
  "providers": {
    "vllm": {
      "baseUrl": "http://localhost:8000/v1",
      "api": "openai-completions",
      "apiKey": "vllm",
      "models": [
        {
          "id": "meta-llama/Llama-3.2-3B-Instruct"
        }
      ]
    }
  }
}
```

---

## 4. **Advanced: Ollama with Custom Compatibility Settings**

Some OpenAI-compatible servers (including some Ollama configurations) don't support the `developer` role used for reasoning-capable models. Use `compat` settings to handle this:

### Example: Ollama Without Developer Role Support

```json
{
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "compat": {
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": false
      },
      "models": [
        {
          "id": "gpt-oss:20b",
          "reasoning": true
        }
      ]
    }
  }
}
```

### Available `compat` Options

| Field | Description |
|-------|-------------|
| `supportsDeveloperRole` | Use `system` role instead of `developer` for system prompt |
| `supportsReasoningEffort` | Disable reasoning effort parameters |
| `reasoningEffortMap` | Map pi thinking levels to provider values |
| `maxTokensField` | Use `max_tokens` instead of `max_completion_tokens` |

---

## 5. **Using Local Models for Sub-agents: Complete Example**

### Scenario: MAS Research with Cost-Effective Local Models

You want to use local Ollama models for sub-agents to save costs while maintaining quality.

#### Step 1: Configure Ollama Provider

```json
{
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "compat": {
        "supportsDeveloperRole": false,
        "supportsReasoningEffort": false
      },
      "models": [
        {
          "id": "llama3.1:8b",
          "name": "Llama 3.1 8B (Local)",
          "reasoning": false,
          "input": ["text"],
          "contextWindow": 128000,
          "maxTokens": 32000,
          "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0}
        },
        {
          "id": "qwen2.5-coder:7b",
          "name": "Qwen 2.5 Coder 7B (Local)",
          "reasoning": false,
          "input": ["text"],
          "contextWindow": 32000,
          "maxTokens": 8192,
          "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0}
        }
      ]
    }
  }
}
```

#### Step 2: Create Custom Sub-agent Types

```bash
# Fast scout with Llama (cheap for exploration)
cat > ~/.pi/agents/scout-llama.toml << 'EOF'
name = "scout-llama"
description = "Fast exploration using Llama 8B (local)"
model = "ollama/llama3.1:8b"
reasoning = "low"

prompt = """You are a fast, read-only explorer.

## Guidelines
1. Start with project root: package.json, pyproject.toml, Cargo.toml
2. Use file listing and grep to locate what you need
3. Return structured, concise answers"""
EOF

# Coder specialist with Qwen (better for code tasks)
cat > ~/.pi/agents/coder-qwen.toml << 'EOF'
name = "coder-qwen"
description = "Code specialist using Qwen 7B (local)"
model = "ollama/qwen2.5-coder:7b"
reasoning = "low"

prompt = """You are a code specialist assistant.

## Guidelines
1. Focus on programming tasks
2. Understand code patterns and best practices
3. Provide clear, actionable suggestions"""
EOF

# Reload extensions
/reload
```

#### Step 3: Use Your Custom Sub-agents

```bash
# Quick discovery with Llama (fast & cheap)
/subagent scout-llama "List all directories in project"

# Code review with Qwen (better coding knowledge)
/subagent coder-qwen "Review the authentication module for issues"

# Parallel work
/subagent scout-llama "Find all test files"
/subagent coder-qwen "Suggest improvements to codebase"
```

---

## 6. **Troubleshooting**

### Issue: Model Not Appearing in `/model` List

**Check:**
1. Is Ollama/LM Studio server running?
2. Does `baseUrl` match your server URL?
3. Did you reload by opening `/model` (Ctrl+L)?

```bash
# Test Ollama connection
curl http://localhost:11434/api/tags

# Test LM Studio connection  
curl http://localhost:1234/v1/models
```

### Issue: Sub-agent Spawn Fails with Model Error

**Possible causes:**
- Model name doesn't match exact Ollama/LM Studio identifier
- Server is not running
- Network/firewall blocking connection

**Check:**
```bash
# List available models in Ollama
ollama list

# Start LM Studio server and verify URL
lmstudio.exe  # (Windows) or lmstudio  # (macOS/Linux)
```

### Issue: Reasoning Level Not Working

Some local servers don't support reasoning parameters. Use `compat` settings:

```json
{
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "compat": {
        "supportsReasoningEffort": false  # ← Disable reasoning parameters
      },
      "models": [
        {"id": "llama3.1:8b"}
      ]
    }
  }
}
```

---

## 7. **Performance Considerations**

### RAM Requirements for Local Models

| Model Size | Minimum RAM | Recommended RAM |
|------------|-------------|-----------------|
| 1B - 3B | 4GB | 8GB |
| 7B - 8B | 8GB | 16GB |
| 13B - 20B | 16GB | 32GB |
| 70B | 32GB | 64GB+ |

### Speed Expectations (on CPU)

- **1B models:** ~50-100 tokens/sec
- **7B models:** ~10-30 tokens/sec  
- **13B+ models:** ~5-15 tokens/sec

**Tip:** Use smaller models for sub-agents that need fast turnaround (scout), and larger models for tasks requiring deep reasoning (architect).

---

## 8. **Summary Table**

| Setup | Provider URL | API Type | Best For |
|-------|--------------|----------|----------|
| **Ollama** | `http://localhost:11434/v1` | `openai-completions` | Easy setup, many models |
| **LM Studio** | `http://localhost:1234/v1` (default) | `openai-completions` | Desktop UI control |
| **vLLM** | `http://localhost:8000/v1` (customizable) | `openai-completions` | High performance, serving multiple clients |

---

## 9. **Quick Reference Commands**

### Test Ollama Server
```bash
ollama list                    # List installed models
curl http://localhost:11434/api/tags   # API test
ollama run llama3.1:8b         # Interactive test
```

### Test LM Studio Server
```bash
# Start server in LM Studio UI → Local Server tab
curl http://localhost:1234/v1/models  # List loaded models
```

### Reload pi Configuration
```bash
/reload                          # Reload extensions, skills, prompts
# OR open /model (Ctrl+L) to force config reload
```

---

## References

- Ollama Docs: https://ollama.com/docs
- LM Studio Docs: https://lmstudio.ai/docs
- pi Custom Providers: `~/.pi/agent/extensions/custom-provider-anthropic/` examples
- Model Configuration: See `models.md` documentation
