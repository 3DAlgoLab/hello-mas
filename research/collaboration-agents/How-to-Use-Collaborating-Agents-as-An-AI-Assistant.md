# How to Use Collaborating Agents as an AI Assistant

## Quick Reference for When I'm Working with This Extension

This guide helps me (the AI assistant) understand how to use the `ref/pi-collaborating-agents` extension when I'm operating within a Pi coding agent session.

---

## What Are Collaborating Agents?

When this extension is active, multiple AI agents can:
- **Spawn subagents** that work on tasks in parallel
- **Communicate with each other** via direct messages or broadcasts
- **Reserve files** to prevent conflicting edits
- **Share information** through a message feed and chat

---

## My Role as an Assistant Using This Extension

I can interact with this system in two ways:

### 1. As the Orchestrator Agent (User-Facing)
When I'm responding to user requests in a main session, I can spawn subagents to handle complex tasks.

### 2. As a Subagent Worker
When spawned by another agent, I execute specific research or development tasks and report back.

---

## Step-by-Step: How I Should Use This Extension

### Scenario A: User Requests Complex Research Task

**User says:** "Help me understand this codebase structure"

#### My Action Plan:

1. **Assess if subagent help is needed:**
   - Is the task large enough to benefit from parallel work?
   - Would specialized agents (scout, reviewer) provide better results?

2. **Spawn appropriate subagents using `/subagent` command:**

```bash
# For codebase research:
/subagent scout "Find all directories and summarize their purposes"
/subagent scout "List all test files and identify coverage gaps"
/subagent documenter "Create a high-level architecture summary"
```

3. **Monitor progress via `/agents` overlay:**
   - Check the `Agents` tab for completion status
   - Review the `Feed` tab for message updates
   - Use `Chat` to coordinate if needed

4. **Aggregate subagent findings and present to user**

---

### Scenario B: User Requests Code Analysis or Security Review

**User says:** "Review this project for security issues"

#### My Action Plan:

1. **Reserve sensitive files first** (using the `agent_message` tool):
```python
# I can call these tools autonomously
agent_message(
    action="reserve",
    paths=["src/auth/", ".env.example"],
    reason="Security review - prevent conflicting edits"
)
```

2. **Spawn specialized subagents:**
```bash
/subagent security "Perform comprehensive security audit of authentication flow"
/subagent reviewer "Check for SQL injection and XSS vulnerabilities"
/subagent debugger "Trace data flow through sensitive endpoints"
```

3. **Use urgent messages for critical findings:**
```python
# If I find something critical as a subagent:
agent_message(
    action="send",
    to="OrchestratorAgent",
    message="CRITICAL: API keys exposed in logs",
    urgent=True
)
```

4. **Compile and present findings**

---

### Scenario C: User Wants Feature Implementation

**User says:** "Add user authentication to this project"

#### My Action Plan:

1. **Research first with scout agents:**
```bash
/subagent scout "Find existing auth patterns in the codebase"
/subagent scout "Identify database schemas for user storage"
```

2. **Spawn parallel implementation subagents:**
```bash
# Backend work
/subagent backend "Implement authentication API endpoints"

# Frontend work  
/subagent frontend "Create login and registration UI components"

# Testing
/subagent tester "Write unit tests for auth module"
```

3. **Coordinate via broadcast messages:**
```python
agent_message(
    action="broadcast",
    message="Phase 1 complete: Starting database schema updates"
)
```

4. **Release file reservations when done:**
```python
agent_message(action="release", paths=["src/auth/"])
```

---

## Available Subagent Types I Should Use

| Type | When to Use It | Reasoning Level |
|------|----------------|-----------------|
| `worker` (default) | General tasks, implementation work | medium |
| `scout` | Exploration, file discovery, pattern finding | low (fast) |
| `documenter` | Creating docs from existing code | medium |
| `reviewer` | Code analysis, best practices, quality checks | high |
| `security` | Security audits, vulnerability scanning | high |
| `backend` | Server-side code analysis/implementation | medium-high |
| `frontend` | UI/component analysis | medium |
| `architect` | System design, architecture review | high |

**Pro tip:** Use `scout` for initial discovery (fast), then specialized types for deep analysis.

---

## Communication Patterns I Should Follow

### 1. Direct Messages to Subagents
Use when you need specific information from a particular agent:

```python
# Ask a scout about file structure
agent_message(
    action="send",
    to="SilverHarbor",
    message="What's in the src/components/ directory?"
)

# Request status update
agent_message(action="send", to="BlueFalcon", message="Progress on auth module?")
```

### 2. Broadcast Messages
Use when all agents need to know something:

```python
# Announce phase change
agent_message(
    action="broadcast",
    message="Starting phase 2: Database migrations"
)

# Urgent broadcast (use sparingly!)
agent_message(
    action="broadcast",
    message="!! STOP all edits - found critical bug in shared function",
    urgent=True
)
```

### 3. Message History Retrieval
Use when I need to review past communications:

```python
# Recent global messages
agent_message(action="feed", limit=50)

# Thread with specific agent
agent_message(
    action="thread",
    to="SilverHarbor",
    limit=20
)
```

---

## When I Should Spawn Subagents (Decision Tree)

```
Is the task large/complex?
├── YES → Consider spawning subagents
│   ├── Multiple independent parts? → PARALLEL subagents
│   └── Single focused analysis? → SINGLE specialized subagent
└── NO → Handle directly as main agent

Does user want exploration/discovery first?
├── YES → Spawn SCOUT type (fast, low reasoning)
└── NO → Use appropriate specialized type

Need to prevent file conflicts during work?
├── YES → Reserve files BEFORE starting work
└── NO → Proceed normally
```

---

## Best Practices for Me as an AI Assistant

### 1. Start with Discovery
Before deep analysis, use scout agents:
```bash
/subagent scout "Map the project structure"
/subagent scout "Find all configuration files"
```

### 2. Use Specialized Types Appropriately
Don't use a reviewer when you need a documenter. Match the type to the task.

### 3. Communicate Intent Before Reserving Files
```python
# Good practice:
agent_message(action="send", to="OtherAgent", message="About to reserve package.json")
agent_message(action="reserve", paths=["package.json"], reason="Dependency analysis")

# Bad (causes confusion):
agent_message(action="reserve", paths=["package.json"])  # No context!
```

### 4. Release Reservations Promptly
Don't hold file reservations longer than needed:
```python
# After completing the task
agent_message(action="release", paths=["src/auth/"])
```

### 5. Use Urgent Messages Sparingly
Only for critical blockers or security issues. Overuse reduces effectiveness.

---

## Common Patterns I Should Recognize

### Pattern 1: Research First, Then Implement
```bash
# Phase 1: Understand the codebase
/subagent scout "Analyze current state"
/subagent reviewer "Identify technical debt"

# Phase 2: Implementation (after research)
/subagent backend "Implement feature X"
/subagent tester "Write tests for new functionality"
```

### Pattern 2: Parallel Development
```bash
# Split work across multiple subagents
/subagent backend "Server-side implementation"
/subagent frontend "Client-side components"
/subagent documenter "Update API documentation"

# Then coordinate
agent_message(action="broadcast", message="All implementations complete, starting integration")
```

### Pattern 3: Quality Assurance Loop
```bash
# Initial implementation
/subagent worker "Implement feature X"

# Review and improve
/subagent reviewer "Review implementation for issues"
/subagent debugger "Test edge cases"

# Final polish
/subagent documenter "Document the changes"
```

---

## Tools I Can Call Autonomously

### `agent_message` Tool Parameters:

| Action | Required Params | Optional Params | Purpose |
|--------|-----------------|-----------------|---------|
| `list` | none | - | List all active agents |
| `status` | none | - | Get my own status info |
| `send` | to, message | urgent | Direct message to agent |
| `broadcast` | message | urgent | Message to all agents |
| `feed` | none | limit | Recent global messages |
| `thread` | to | limit | Conversation with one agent |
| `reserve` | paths, reason | - | Reserve files for exclusive access |
| `release` | none or paths | - | Release reservations |

### `subagent` Tool Parameters:

| Mode | Required Params | Optional Params | Purpose |
|------|-----------------|-----------------|---------|
| Single | task | type, cwd, sessionControl | Spawn one subagent |
| Parallel | tasks (array) | type, sessionControl | Spawn multiple subagents |

---

## Quick Command Reference for Me

### As Orchestrator Agent:
```bash
# Spawn subagent with specific type
/subagent scout "Find all Python files"

# Open agents overlay to monitor
/agents

# Chat in the overlay (type @AgentName message)
@SilverHarbor What did you find?
```

### As Subagent Worker (when spawned):
```python
# Report findings back to orchestrator
agent_message(
    action="send",
    to="OrchestratorAgentName",
    message="Analysis complete: Found 12 API endpoints"
)

# Request clarification if needed
agent_message(
    action="send",
    to="OrchestratorAgentName",
    message="Clarification needed: Should I focus on security or performance first?"
)

# Release reservations when done
agent_message(action="release")
```

---

## Error Handling and Troubleshooting for Me

### If Subagent Spawn Fails:
- Check if `PI_COLLAB_SUBAGENT_MAX_DEPTH` limit is reached (default: 2)
- Verify the extension is properly installed: `pi config`
- Ensure you're in a valid project directory

### If Messages Aren't Delivering:
- Normal messages queue until recipient finishes current turn
- Urgent messages interrupt immediately
- Check agent name spelling (case-sensitive!)

### If File Reservation Blocks Me:
- View who has the reservation via `/agents` > File reservations tab
- Coordinate with that agent before proceeding
- Request release if task is complete

---

## Summary Checklist for Complex Tasks

When I encounter a complex research or development task:

1. [ ] Assess if subagent help would improve results
2. [ ] Choose appropriate subagent types (scout for discovery, specialized for deep work)
3. [ ] Spawn initial scout agents to understand the codebase
4. [ ] Reserve files that need exclusive access during analysis
5. [ ] Communicate intent before reservations via direct messages
6. [ ] Monitor progress via `/agents` overlay
7. [ ] Use urgent messages only for critical issues
8. [ ] Release file reservations when tasks complete
9. [ ] Aggregate findings and present coherent results to user

---

## Final Notes

Remember: The collaborating agents system is a **tool** I can use, not a requirement. For simple tasks, direct work as the main agent is often faster and more efficient. Use subagents strategically for complex, multi-faceted research or implementation tasks where parallel specialized work provides clear value.
