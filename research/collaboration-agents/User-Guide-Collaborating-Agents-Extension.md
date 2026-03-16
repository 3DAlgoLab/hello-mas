# User Guide: Using Collaborating Agents Extension with Pi Coding Agent

## A Practical Guide for Users (You!)

This guide helps you understand how to use the **Collaborating Agents** extension when working with your Pi coding agent.

---

## What Can This Extension Do For You?

When activated, this extension lets you:
- **Spawn multiple AI subagents** that work in parallel on different tasks
- **Assign specialized roles** (scout, reviewer, documenter, etc.) to each subagent
- **Monitor all active agents** through an easy-to-use overlay
- **Coordinate between agents** using direct messages or broadcasts
- **Prevent file conflicts** by reserving files for exclusive editing

---

## Quick Start: Your First Subagent

### Step 1: Install the Extension (if not already done)

```bash
pi install npm:@baochunli/pi-collaborating-agents
```

Or from git:
```bash
pi install https://github.com/baochunli/pi-collaborating-agents
```

### Step 2: Verify Installation

```bash
pi config
```

Look for `collaborating-agents` extension and `collaboring-agents-system` skill in the list. Press `Esc` to exit.

### Step 3: Spawn Your First Subagent

In your Pi coding agent session, type:

```bash
/subagent "Analyze this project structure"
```

You'll see a confirmation like:
> Spawning subagent SilverHarbor with task: Analyze this project structure

Your subagent is now working in the background!

---

## Understanding Subagent Types

Different tasks need different types of agents. Here's how to choose:

### Basic Types (Always Available)

| Type | Best For | Speed |
|------|----------|-------|
| `worker` (default) | General development, implementation work | Normal |
| `scout` | Exploration, finding files/patterns | **Fast** ⚡ |
| `documenter` | Creating documentation from code | Normal |
| `reviewer` | Code analysis, security checks, best practices | Slow but thorough |

### Specialized Types (Also Available)

| Type | Purpose | When to Use |
|------|---------|-------------|
| `backend` | Server-side code | Analyzing APIs, databases, server logic |
| `frontend` | UI components | Reviewing React/Vue/other frontend code |
| `security` | Security audits | Finding vulnerabilities, authentication issues |
| `debugger` | Debugging | Tracing bugs, understanding error flows |
| `tester` | Testing | Writing unit/integration tests |
| `devops` | Infrastructure | CI/CD, deployment configs, Docker files |
| `architect` | System design | High-level architecture review |
| `migrator` | Migrations | Database migrations, code modernization |

**Pro tip:** Start with `scout` for fast discovery, then use specialized types for deep analysis.

---

## Your Daily Workflow with Subagents

### Scenario 1: Understanding a New Codebase

```bash.ag
# Step 1: Quick overview (fast scout)
/subagent scout "List all directories and their purposes"

# Step 2: Find test files
/subagent scout "Find all test files and summarize coverage"

# Step 3: Deep architecture review
/subagent architect "Analyze overall system design patterns"

# Step 4: Documentation generation
/subagent documenter "Create a README with project overview"
```

**Result:** You get a comprehensive understanding from multiple angles, all in parallel.

### Scenario 2: Security Audit

```bash
# Step 1: Reserve sensitive files first (optional but recommended)
# Note: This requires using the agents overlay chat - see below

# Step 2: Spawn security-focused subagents
/subagent security "Perform comprehensive security review of auth module"
/subagent reviewer "Check for SQL injection and XSS vulnerabilities"
/subagent debugger "Trace data flow through sensitive endpoints"
```

**Result:** Multiple specialized eyes on your code, finding different types of issues.

### Scenario 3: Feature Implementation

```bash
# Step 1: Research existing patterns
/subagent scout "Find how authentication is currently implemented"

# Step 2: Parallel implementation (if appropriate)
/subagent backend "Implement new API endpoint for user profile"
/subagent frontend "Create update profile form component"
/subagent tester "Write integration tests for the feature"
```

**Result:** Faster development through parallel specialized work.

### Scenario 4: Code Review Before Merge

```bash
# Step 1: Comprehensive review
/subagent reviewer "Review all changes in src/auth/ for issues"

# Step 2: Security check
/subagent security "Verify no new vulnerabilities introduced"

# Step 3: Documentation update
/subagent documenter "Update API docs for modified endpoints"
```

**Result:** Thorough quality assurance before merging.

---

## The /agents Overlay: Your Control Center

Open the agents overlay anytime with:

```bash
/agents
```

This opens an integrated panel with **4 tabs**:

### Tab 1: Agents
- Lists all active and recently completed subagents
- Shows their status (session pending, working, completed)
- Click any agent to switch to that session for detailed view
- Real-time updates as agents complete tasks

### Tab 2: Feed
- Recent message activity across all agents
- See what each agent is reporting
- Useful for tracking progress without switching contexts

### Tab 3: File Reservations
- Shows which files/directories are reserved by which agent
- Displays the reason for reservation
- Helps you understand why an edit might be blocked

### Tab 4: Chat
- Shared chat stream visible to all agents
- **Direct messages:** `@AgentName Your message here`
- **Broadcasts:** `@all Your message here`
- **Urgent messages:** Prefix with `!!` like `@All !! Critical issue found`

---

## Messaging Guide: Talking to Subagents

### Direct Messages (Private)

Use the Chat tab or `/subagent` command:

```bash
# In the /agents overlay Chat tab, type:
@SilverHarbor What files did you find in src/api/?

@BlueFalcon Progress on authentication module?

# Urgent direct message (interrupts current work immediately):
@Reviewer !! Critical security issue found, need immediate review
```

### Broadcast Messages (To All Agents)

Use when all agents should know:

```bash
# In the /agents overlay Chat tab, type:
@all Starting phase 2 of analysis

@all !! STOP all edits in src/server/ - found critical bug
```

**Note:** Urgent messages (`!!`) interrupt agents immediately. Use sparingly for true emergencies!

---

## File Reservations: Preventing Conflicts

When multiple subagents work on the same project, they might try to edit the same files simultaneously. The reservation system prevents this chaos.

### How to Reserve Files

You can reserve files through the Chat tab in `/agents`:

```bash
# In the /agents overlay Chat tab, type:
@ScoutAgent I'm analyzing package.json, please avoid editing it

# Or directly via tool call (if you're writing scripts):
agent_message(action="reserve", paths=["src/auth/"], reason="Security audit in progress")
```

### Understanding Reservation Messages

When an agent tries to edit a reserved file, they'll see:
> Edit blocked: src/auth/login.tsx is currently reserved by BlueFalcon for "security review". Please coordinate via @BlueFalcon message before proceeding.

This tells you:
1. **Who** has the reservation (BlueFalcon)
2. **What** files are affected (src/auth/login.tsx)
3. **Why** it's reserved (security review)
4. **How to coordinate** via direct message

### Releasing Reservations

When done working on reserved files:

```bash
# In the /agents overlay Chat tab, type:
@BlueFalcon I'm finished with security review, releasing reservations

# Or release all your reservations:
agent_message(action="release")

# Release specific paths only:
agent_message(action="release", paths=["src/auth/"])
```

---

## Advanced Techniques

### Technique 1: Parallel Subagents for Independent Tasks

Spawn multiple subagents at once for different aspects of a project:

```bash
/subagent scout "Count all test files"
/subagent backend "Analyze server-side code patterns"
/subagent frontend "Review frontend component structure"
```

All three run simultaneously, and you get results from each.

### Technique 2: Chained Research (One Agent's Output Feeds Another)

1. First agent discovers information
2. Second agent uses that info for deeper analysis

```bash
# Step 1: Discovery
/subagent scout "Find all database migration files"

# Step 2: Based on findings, analyze them (do this after step 1 completes)
/subagent reviewer "Review the discovered migration files for issues"
```

### Technique 3: Using Custom Subagent Types

Create specialized agents for your project's unique needs.

**Example:** Create `~/.pi/agents/my-specialist.toml`:

```toml
name = "my-specialist"
description = "Specialized for finding Python files only"
model = "openai/gpt-4o-mini"
reasoning = "low"
prompt = """You are a Python file discovery specialist.

## Guidelines
- Focus on .py, .pyi, and __init__.py files
- Map the Python package structure
- Identify entry points and main modules
"""
```

Then use it:
```bash
/subagent my-specialist "Find all Python modules in this project"
```

**Configuration locations:**
- `~/.pi/agents/*.toml` (user-wide, preferred)
- `<project>/.pi/agents/*.toml` (project-specific, overrides user config)

---

## Common Use Cases & Templates

### Template 1: Full Project Audit

```bash
# Discovery phase
/subagent scout "Map the entire project structure"
/subagent scout "Find all configuration files and their purposes"

# Analysis phase
/subagent reviewer "Review code quality across all modules"
/subagent security "Perform comprehensive security audit"
/subagent debugger "Identify common error patterns"

# Documentation phase
/subagent documenter "Create comprehensive project documentation"
```

### Template 2: Feature Addition

```bash
# Understand existing implementation
/subagent scout "How is similar functionality currently implemented?"

# Plan the change
/subagent architect "Propose integration approach for new feature"

# Implement in parallel (if appropriate)
/subagent backend "Add server-side logic"
/subagent frontend "Create UI components"
/subagent tester "Write tests for new functionality"
```

### Template 3: Debugging Session

```bash
# Understand the flow
/subagent debugger "Trace execution path to error location"

# Find root cause
/subagent reviewer "Review code around error for logical issues"

# Verify fix approach
/subagent architect "Propose solution that doesn't introduce side effects"
```

---

## Troubleshooting

### Issue: Subagent Not Starting

**Possible causes:**
- Extension not installed properly
- Session depth limit reached (default max: 2 levels deep)
- Invalid project directory

**Solutions:**
1. Verify installation: `pi config`
2. Check depth limits are not blocking spawns
3. Ensure you're in a valid project root

### Issue: Messages Not Delivering to Subagent

**Possible causes:**
- Normal messages queue until recipient finishes current turn (by design)
- Urgent messages should interrupt immediately - check agent name spelling
- Agent might be blocked waiting for your input

**Solutions:**
1. Wait a moment and try again (normal messages have delay)
2. Use urgent prefix `!!` for immediate attention: `@AgentName !! Your message`
3. Check agent status in `/agents` > Agents tab

### Issue: Edit Blocked by Reservation

**Possible causes:**
- Another subagent has reserved the file you're trying to edit
- Reservation hasn't been released yet

**Solutions:**
1. View reservations: Open `/agents` > File reservations tab
2. Coordinate with reserving agent via direct message
3. Request release if task is complete (or wait for completion)

### Issue: Too Many Subagents Running

**Possible causes:**
- Each subagent consumes resources
- Too many concurrent agents can slow things down

**Solutions:**
1. Wait for some to complete before spawning more
2. Use the `/agents` > Agents tab to monitor progress
3. Consider sequential vs parallel approaches based on task dependencies

---

## Best Practices

### Do's ✅

- **Start with scout subagents** for fast discovery before deep analysis
- **Use specialized types** that match your task (security for security reviews, etc.)
- **Monitor via /agents overlay** to track progress without switching contexts
- **Reserve files** when multiple agents might touch the same code
- **Release reservations promptly** when tasks complete
- **Communicate intent** before reserving: `@Agent I'm about to reserve package.json`

### Don'ts ❌

- **Don't overuse urgent messages** (`!!`) - they interrupt work and should be reserved for true emergencies
- **Don't hold reservations longer than needed** - release them when done
- **Don't spawn subagents without purpose** - use them strategically, not for every small task
- **Don't ignore the /agents overlay** - it's your control center!

---

## Quick Reference Card

| Command | What It Does | Example |
|---------|--------------|---------|
| `/subagent "task"` | Spawn subagent with default type | `/subagent "Analyze project structure"` |
| `/subagent scout "task"` | Spawn fast exploration agent | `/subagent scout "Find all .ts files"` |
| `/agents` | Open control center overlay | Just type: `/agents` |
| `@AgentName message` | Direct message to specific agent | `@SilverHarbor What did you find?` |
| `@all message` | Broadcast to all agents | `@all Starting phase 2 analysis` |
| `!! message` | Urgent message (interrupts) | `@Reviewer !! Critical issue found!` |

---

## Summary

The Collaborating Agents extension transforms your Pi coding agent from a single worker into a team of specialized assistants. By understanding:

1. **When to spawn subagents** (complex tasks benefit most)
2. **Which type to use** (match the tool to the task)
3. **How to monitor progress** (the `/agents` overlay is your friend)
4. **How to coordinate** (direct messages, broadcasts, reservations)

...you can tackle much larger and more complex projects with confidence!

Start simple: try one subagent for a discovery task, then explore the `/agents` overlay to see what's happening. From there, gradually build more sophisticated workflows as you become comfortable with the system.

---

## Uninstall (If Needed)

To remove this extension:

```bash
pi remove npm:@baochunli/pi-collaborating-agents
```

Or if installed from git:
```bash
pi remove https://github.com/baochunli/pi-collaborating-agents
```
