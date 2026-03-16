# TODO - Multi-Agent System Tasks

## How to Use This File

This file serves as a task tracking system for the MAS project. When you want to execute tasks automatically with sub-agents, use the format below.

---

## Task Format for Automatic Sub-agent Spawning

### Basic Format

```markdown
[ ] TASK: <description>
    TYPE: <subagent-type>  # scout, worker, architect, etc. (optional)
    MODEL: <model-name>    # e.g., ollama/llama3.1:8b (optional)
    PRIORITY: <high|medium|low>
```

### Example Tasks

```markdown
[ ] TASK: Analyze project structure and list all directories
    TYPE: scout
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: high

[ ] TASK: Review codebase for security vulnerabilities
    TYPE: security
    MODEL: openai/gpt-4o-mini
    PRIORITY: medium

[ ] TASK: Design system architecture for multi-agent coordination
    TYPE: architect
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: high
```

---

## Task Types Reference

| Type | Best For | Speed | Model Recommendation |
|------|----------|-------|---------------------|
| **scout** | Discovery, file finding | Fast | ollama/llama3.1:8b (fast & cheap) |
| **worker** | Implementation tasks | Normal | Default (inherits parent model) |
| **architect** | System design | Slow but thorough | anthropic/claude-3-5-sonnet |
| **reviewer** | Code review, security | Medium | openai/gpt-4o-mini |
| **debugger** | Debugging issues | Normal | ollama/qwen2.5-coder:7b |
| **documenter** | Documentation generation | Fast | ollama/llama3.1:8b |

---

## Automation Strategy Examples

### Strategy 1: Quick Discovery First

```markdown
[ ] TASK: Initial project discovery (scout)
    TYPE: scout
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: high
    
[ ] TASK: Based on discovery results, create architecture plan
    TYPE: architect
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: medium
```

**Execution Order:** Complete scout first → Review output → Execute architect task

---

### Strategy 2: Parallel Analysis

```markdown
[ ] TASK: Analyze backend code patterns
    TYPE: backend
    MODEL: openai/gpt-4o-mini
    PRIORITY: high
    
[ ] TASK: Analyze frontend component structure  
    TYPE: frontend
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: high
    
[ ] TASK: Review both for integration points
    TYPE: architect
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: medium (depends on above two)
```

**Execution Order:** Run backend and frontend scouts in parallel → Then use architect to analyze integration

---

### Strategy 3: Iterative Refinement Loop

```markdown
[ ] TASK: Initial code implementation
    TYPE: worker
    MODEL: openai/gpt-4o-mini
    PRIORITY: high
    
[ ] TASK: Review implementation for issues
    TYPE: reviewer
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: medium (after first task)

[ ] TASK: Fix identified issues
    TYPE: worker
    MODEL: openai/gpt-4o-mini  
    PRIORITY: low (after review completes)
```

**Execution Order:** Implement → Review → Fix based on feedback

---

## Automatic Sub-agent Execution Commands

### Manual Spawning (Recommended for Control)

```bash
# Spawn a scout for quick discovery
/subagent scout "Analyze project structure"

# Use specific model
/subagent --models ollama/llama3.1:8b worker "Implement feature X"

# Parallel spawns
/subagent backend "Review server code"
/subagent frontend "Review UI components"
```

### Using Agent Message for Coordination

```bash
# Open agents overlay
/agents

# In Chat tab, coordinate work
@ScoutAgent What files did you find?
@all Starting phase 2 - please share findings
!! Urgent: Critical issue found, stop all edits!
```

---

## Task Execution Workflow

### Step 1: Review Tasks in This File

Read through the TODO items to understand what needs to be done.

### Step 2: Prioritize and Order

Decide which tasks should run first based on dependencies.

### Step 3: Spawn Sub-agents

Use `/subagent` command with appropriate type and model:

```bash
# Example execution sequence
/subagent scout "Map project structure"    # Fast discovery
/subagent architect "Design architecture"  # Deep analysis (after scout)
/subagent worker "Implement feature"       # Implementation (after design)
```

### Step 4: Monitor Progress

Open `/agents` to see all active sub-agents and their status.

### Step 5: Collect Results

Check each completed sub-agent's session via `/tree` or direct messages.

---

## Example: Complete Feature Development Workflow

```markdown
[ ] TASK: Discover existing patterns (how is similar feature implemented?)
    TYPE: scout  
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: high
    
[ ] TASK: Design new feature integration
    TYPE: architect
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: medium (depends on discovery)

[ ] TASK: Implement backend API endpoint
    TYPE: worker
    MODEL: openai/gpt-4o-mini
    PRIORITY: high (after design approved)

[ ] TASK: Create frontend UI component  
    TYPE: worker
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: medium (parallel with backend)

[ ] TASK: Write integration tests
    TYPE: tester
    MODEL: openai/gpt-4o-mini
    PRIORITY: low (after implementation complete)

[ ] TASK: Update API documentation
    TYPE: documenter
    MODEL: ollama/llama3.1:8b
    PRIORITY: low (final step)
```

---

## Tips for Effective Task Management

### Do's ✅
- Use **scout** first for quick discovery before deep analysis
- Start with cheaper local models (Ollama) for exploration tasks
- Run independent tasks in parallel when possible
- Check `/agents` overlay regularly to monitor progress
- Release file reservations promptly after use

### Don'ts ❌
- Don't spawn too many sub-agents at once (max 8 recommended)
- Don't hold file reservations longer than necessary  
- Don't ignore urgent messages - they interrupt for critical issues
- Don't forget to release reservations when tasks complete

---

## Recent Tasks Log

### March 16, 2026

**Session: MAS Research Setup**

- [x] Installed collaborating-agents extension from local clone
- [x] Created custom sub-agent types with Ollama models
- [ ] TODO: Execute discovery tasks on current project (pending)
- [ ] TODO: Design multi-agent coordination architecture (pending)

---

## Quick Command Reference

```bash
# Spawn subagent with specific type
/subagent <type> "task description"

# Use custom model for spawn  
/subagent --models <provider>/<model> worker "implementation task"

# Open agents control center
/agents

# Direct message to specific agent
@AgentName Your message here

# Broadcast to all agents
@all Your broadcast message

# Urgent interrupt message
@All !! Critical issue found!

# Release file reservations
agent_message({ action: "release" })
```

---

## Model Selection Guide

| Use Case | Recommended Model | Reason |
|----------|------------------|--------|
| **Fast discovery** | `ollama/qwen2.5-coder:7b` | Fast, cheap, good for exploration |
| **Deep analysis** | `anthropic/claude-3-5-sonnet` | Better reasoning for complex tasks |
| **Code implementation** | `openai/gpt-4o-mini` | Good balance of speed and quality |
| **Documentation** | `ollama/llama3.1:8b` | Fast, sufficient for writing docs |

---

## Next Steps (Current Session)

```markdown
[ ] TASK: Review existing research documents in /research folder
    TYPE: scout
    MODEL: ollama/qwen2.5-coder:7b
    PRIORITY: high
    
[ ] TASK: Identify gaps in MAS implementation knowledge  
    TYPE: reviewer
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: medium

[ ] TASK: Propose concrete next experiments to run
    TYPE: architect
    MODEL: anthropic/claude-3-5-sonnet
    PRIORITY: high (depends on above)
```

---

## Notes from Previous Sessions

**2026-03-16:** 
- Successfully set up Ollama integration for cost-effective sub-agent work
- Created custom sub-agent types: scout-local, coder-qwen with local models
- Ready to begin practical MAS experiments once discovery tasks complete

