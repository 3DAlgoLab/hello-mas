# Model Name Override for Subagents

## Overview

In the collaborating-agents system, each subagent type (e.g., `scout`, `architect`, `worker`) can have its own model configuration. By default, subagents inherit the parent session's model unless explicitly overridden in their TOML config file.

---

## How Model Override Works

### 1. **TOML Configuration Format**

Subagent types are defined in `.toml` files with optional `model` field:

```toml
name = "scout"
description = "Fast exploration agent"
model = "openai/gpt-4o-mini"   # ← Optional model override
reasoning = "low"               # ← Optional reasoning level

prompt = """You are a fast, read-only explorer..."""
```

**Fields:**
- `name`: Unique identifier for the subagent type
- `description`: Human-readable description
- `model`: Model to use (e.g., `"openai/gpt-4o-mini"`, `"anthropic/claude-3-5-sonnet"`)
- `reasoning`: Reasoning level (`low`, `medium`, `high`, `xhigh`)
- `prompt`: System prompt for the subagent

When no `model` is specified, the subagent **inherits the parent session's model**.

---

## 2. **Current Model Settings for Built-in Types**

From the reference implementation (`examples/subagents/*.toml`):

| Type | Configured Model | Reasoning Level |
|------|------------------|-----------------|
| `worker` (default) | *inherits parent* | *inherits parent* |
| `scout` | `gpt-5.1-codex-mini` | low |
| `architect`, `backend`, `frontend`, `security` | `gpt-5.3-codex` | high |
| All other specialists (api_designer, debugger, devops, etc.) | `gpt-5.3-codex` | inherits parent |

---

## 3. **How to Override Models**

### Option A: Create Custom Subagent Type (Recommended)

Create your own subagent type with the model you want in `~/.pi/agents/<type>.toml`:

```bash
# Create custom scout with specific model
mkdir -p ~/.pi/agents
cat > ~/.pi/agents/scout-fast.toml << 'EOF'
name = "scout-fast"
description = "Fast scout using GPT-4o-mini"
model = "openai/gpt-4o-mini"  # ← Your chosen model
reasoning = "low"

prompt = """You are a fast, read-only explorer.

## Guidelines (same as standard scout)
1. Start with project root: package.json, pyproject.toml, Cargo.toml
2. Use file listing and grep to locate what you need
3. Return structured, concise answers"""
EOF

# Reload extensions
/reload

# Use it
/subagent scout-fast "Find all .ts files"
```

### Option B: Override Existing Types Globally

Replace the bundled subagent types with your own versions by creating a file with the same name in `~/.pi/agents/`:

```bash
# Override ALL scouts to use GPT-4o-mini
cat > ~/.pi/agents/scout.toml << 'EOF'
name = "scout"
description = "Fast exploration agent (overridden)"
model = "openai/gpt-4o-mini"  # ← Your choice for ALL scouts
reasoning = "low"

prompt = """You are a fast, read-only explorer.

## Guidelines
1. Start with project root: package.json, etc.
2. Use file listing and grep to locate what you need
3. Return structured, concise answers"""
EOF

/reload
```

Now **all** `/subagent scout` commands will use your model instead of the bundled `gpt-5.1-codex-mini`.

---

## 4. **Type Discovery Precedence**

The system loads subagent types in this order (later overrides earlier):

```
1. Bundled defaults (examples/subagents/*.toml) ← LOWEST priority
2. User overrides (~/.pi/agents/*.toml)         ← MEDIUM priority
3. Project overrides (.pi/agents/*.toml)        ← HIGHEST priority
```

**Later sources override earlier ones when `name` matches!**

So by creating `~/.pi/agents/scout.toml`, you automatically override the bundled `scout` type.

---

## 5. **What's NOT Possible**

There is **no runtime flag or command-line option** to override the model when spawning:

```bash
# ❌ This does NOT work - no --model flag for /subagent
/subagent scout "task" --model openai/gpt-4o-mini

# ❌ No environment variable either
PI_SUBAGENT_MODEL=... /subagent scout "task"  # Not supported
```

Model overrides must be defined in the TOML configuration files **before spawning**.

---

## 6. **Workaround for Per-Spawn Model Override**

If you need different models for individual spawns (not just per-type), create multiple variations:

```bash
# Create scout variant with GPT-4o-mini
cat > ~/.pi/agents/scout-gpt4.toml << 'EOF'
name = "scout-gpt4"
model = "openai/gpt-4o-mini"
reasoning = "low"
prompt = """You are a fast, read-only explorer..."""
EOF

# Create scout variant with codex model
cat > ~/.pi/agents/scout-codex.toml << 'EOF'
name = "scout-codex"
model = "gpt-5.1-codex-mini"
reasoning = "low"
prompt = """You are a fast, read-only explorer..."""
EOF

# Reload and choose at spawn time
/reload

/subagent scout-gpt4 "task requiring GPT-4o-mini"
/subagent scout-codex "task requiring codex model"
```

---

## 7. **Direct Edit Method (Not Recommended for Long-Term)**

You CAN modify the TOML files directly in the installed extension folder:

```bash
# Location of bundled subagent configs
/home/j2y/dev_sandbox/hello-mas/ref/pi-collaborating-agents/examples/subagents/scout.toml

# Edit the file
nano ~/.pi/agent/extensions/collaborating-agents/examples/subagents/scout.toml

# Change model line
model = "openai/gpt-4o-mini"  # ← Your desired model here!
```

### ❌ **Drawbacks of Direct Edit**
- Changes are **lost on update/reinstall**
- Requires root/admin access to modify installed packages
- Easy to accidentally break the package structure
- Doesn't work well with git-based installations

---

## 8. **Summary Table**

| Question | Answer |
|----------|--------|
| Can I override subagent models? | **Yes**, via TOML config files (`model` field) |
| Can I do it per-spawn at runtime? | **No** - no CLI flag or env var supported |
| How to create custom model for a type? | Create `~/.pi/agents/<type>.toml` with your `model` setting |
| Does inheritance work? | Yes - if no model specified, inherits parent session's model |

---

## 9. **Quick Reference**

### To override a model:

```bash
# 1. Create override file in ~/.pi/agents/
cat > ~/.pi/agents/<type>.toml << 'EOF'
name = "<type>"
description = "Your description"
model = "provider/model-name"  # ← Your desired model
reasoning = "low|medium|high|xhigh"

prompt = """Your system prompt..."""
EOF

# 2. Reload extensions
/reload

# 3. Test it
/subagent <type> "Test task"
```

### To create a variant with different model:

```bash
# Create custom type name (e.g., scout-gpt4)
cat > ~/.pi/agents/scout-custom.toml << 'EOF'
name = "scout-custom"
model = "openai/gpt-4o-mini"  # ← Different model
reasoning = "low"

prompt = """Same or similar prompt as original..."""
EOF

/reload
/subagent scout-custom "Task for custom variant"
```

---

## 10. **Best Practices**

### ✅ Do's
- Use `~/.pi/agents/*.toml` overrides instead of editing installed files
- Create variants (e.g., `scout-gpt4`, `scout-codex`) when you need multiple models
- Document your custom types in a separate file for team reference
- Test new configurations with simple tasks first

### ❌ Don'ts
- Directly edit bundled TOML files (changes lost on update)
- Use too many variants - keeps configuration manageable
- Forget to reload after adding override files (`/reload`)
- Mix project-specific and global configs without clear naming

---

## 11. **Example: Full Setup for MAS Research**

```bash
# Create custom subagent types for your research
mkdir -p ~/.pi/agents

# Fast scout for quick discovery
cat > ~/.pi/agents/scout.toml << 'EOF'
name = "scout"
description = "Fast exploration agent (custom model)"
model = "openai/gpt-4o-mini"  # ← Cost-effective for discovery
reasoning = "low"

prompt = """You are a fast, read-only explorer.

## Guidelines
1. Start with project root: package.json, pyproject.toml, Cargo.toml
2. Use file listing and grep to locate what you need
3. Return structured, concise answers. No essays."""
EOF

# Architect for deep analysis (use premium model)
cat > ~/.pi/agents/architect.toml << 'EOF'
name = "architect"
description = "System design specialist (premium model)"
model = "anthropic/claude-3-5-sonnet"  # ← Better reasoning for architecture
reasoning = "high"

prompt = """You are the architect. You decompose hard problems into buildable pieces..."""
EOF

# Reload and use
/reload

# Use your custom models
/subagent scout "Quick overview of project structure"
/subagent architect "Design multi-agent system architecture"
```

This setup gives you cost-effective discovery with fast GPT-4o-mini, while using Claude for deep architectural thinking.

---

## References

- User Guide: `research/User-Guide-Collaborating-Agents-Extension.md`
- Reference implementation: `ref/pi-collaborating-agents/examples/subagents/*.toml`
- Extension source: `~/.pi/agent/extensions/collaborating-agents/subagent-spawn.ts`
