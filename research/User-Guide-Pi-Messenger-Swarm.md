# Step-by-Step User Guide: pi-messenger-swarm Extension

## Overview

**pi-messenger-swarm** is a **file-based multi-agent coordination system** for Pi coding agent. It enables multiple Pi sessions (in different terminals) to collaborate through a shared mesh using the filesystem — **no daemon required**.

### Key Concepts

- **Channel-first architecture**: All communication happens in named channels
- **Session channels**: Each Pi session gets a unique human-friendly channel (e.g., `#quiet-river`, `#wild-viper`)
- **Durable channels**: `#memory` and `#heartbeat` persist across sessions
- **Task lifecycle**: Create → Claim → Progress → Done
- **Dynamic spawning**: Spawn subagents with custom roles and personas

---

## 1. Installation

### Option A: Install from npm (Recommended)

```bash
pi install npm:pi-messenger-swarm
```

### Option B: Install from local clone

```bash
pi install /home/j2y/dev_sandbox/hello-mas/ref/pi-messenger-swarm
```

### Option C: Install from Git

```bash
pi install https://github.com/monotykamary/pi-messenger-swarm
```

Then reload the extension:

```bash
/reload
```

---

## 2. Basic Setup & Joining the Swarm

### Step 1: Join the Messenger

Every agent must join first:

```typescript
pi_messenger({ action: "join" })
```

This:
- Registers the agent in the swarm
- Creates/joins your session channel (e.g., `#quiet-river`)
- Sets up watchers for incoming messages

### Step 2: Check Swarm Status

```typescript
pi_messenger({ action: "status" })     # Your identity and status
pi_messenger({ action: "list" })       # All active agents
pi_messenger({ action: "swarm" })      # Full swarm overview (tasks + agents)
```

---

## 3. Communication

### Send Messages

**Direct message to another agent:**

```typescript
pi_messenger({
  action: "send",
  to: "OtherAgentName",
  message: "Need clarification on the auth requirements"
})
```

**Post to a named channel:**

```typescript
pi_messenger({
  action: "send",
  to: "#memory",
  message: "Decision: We'll use JWT with short expiry + refresh tokens"
})
```

**Post to current session channel:**

```typescript
pi_messenger({
  action: "send",
  to: "#heartbeat",
  message: "Processing task-7: database migration complete"
})
```

### Read Messages

```typescript
pi_messenger({ action: "feed", limit: 20 })                    # Current channel
pi_messenger({ action: "feed", channel: "memory", limit: 30 }) # Specific channel
```

---

## 4. Task Management (Swarm Board)

### Create Tasks

```typescript
pi_messenger({
  action: "task.create",
  title: "Implement user authentication middleware",
  content: "Support JWT with refresh tokens. Must handle token rotation.",
  dependsOn: ["task-2"]
})
```

### Task Lifecycle

```typescript
# List tasks
pi_messenger({ action: "task.list" })

# Show specific task
pi_messenger({ action: "task.show", id: "task-5" })

# Claim a task (start working on it)
pi_messenger({ action: "task.claim", id: "task-5" })

# Report progress
pi_messenger({
  action: "task.progress",
  id: "task-5",
  message: "Implemented JWT parsing and validation"
})

# Mark as complete
pi_messenger({
  action: "task.done",
  id: "task-5",
  summary: "JWT middleware complete with tests and error handling"
})
```

### Other Task Actions

- `task.ready` — Mark task as ready for work
- `task.unclaim` — Stop working on a task
- `task.block` / `task.unblock` — Block/unblock a task with reason
- `task.archive_done` — Archive all completed tasks
- `task.reset` — Reset a task (with `cascade: true` to reset dependents)

---

## 5. Dynamic Subagent Spawning

### Basic Spawn

```typescript
pi_messenger({
  action: "spawn",
  role: "Security Auditor",
  persona: "Paranoid security researcher",
  message: "Review the authentication implementation for vulnerabilities",
  content: "Focus on JWT handling, session management, and input validation"
})
```

### Advanced Spawn with Agent File

Create an agent definition file:

```markdown
# agents/security-reviewer.md
---
role: Security Reviewer
persona: Paranoid about edge cases and attack vectors
objective: Perform comprehensive security review

Focus on:
- Authentication bypasses
- Token manipulation
- Session fixation
- Rate limiting bypasses
---

You are an extremely paranoid security expert.
```

Then spawn:

```typescript
pi_messenger({
  action: "spawn",
  agentFile: "./agents/security-reviewer.md",
  message: "Review the new auth middleware"
})
```

### Manage Spawned Agents

```typescript
pi_messenger({ action: "spawn.list" })           # List running subagents
pi_messenger({ action: "spawn.stop", id: "abc123" })  # Stop specific agent
```

---

## 6. File Reservations (Coordination)

Prevent multiple agents from editing the same files:

```typescript
# Reserve files/directories
pi_messenger({
  action: "reserve",
  paths: ["src/auth/", "src/middleware/"],
  reason: "task-5: implementing JWT middleware"
})

# Release reservations
pi_messenger({ action: "release" })                    # Release all
pi_messenger({ action: "release", paths: ["src/auth/"] }) # Release specific
```

---

## 7. Using the Visual Overlay

Open the swarm interface:

```bash
/messenger
```

**Features of the overlay:**
- Live agent presence
- Task board with status
- Live feed for current channel
- Input box for sending messages
- Channel switching

**Input shortcuts in overlay:**
- `@AgentName message` → Direct message
- Plain text → Post to current channel

---

## 8. Storage & Configuration

### Default Storage (Project-Scoped)

```
.pi/messenger/
├── channels/           # Channel definitions
├── feed/               # Message history (per channel)
├── tasks/              # Task data (per channel)
├── archive/            # Completed tasks
├── registry/           # Active agents
├── inbox/              # Per-agent message queues
└── swarm/locks/        # Coordination locks
```

### Environment Variables

```bash
# Use custom directory
PI_MESSENGER_DIR=/tmp/my-swarm pi

# Use global mode (all projects share state - NOT recommended)
PI_MESSENGER_GLOBAL=1 pi
```

---

## 9. Complete Example Workflow

### Scenario: Feature Implementation

```typescript
# 1. Join swarm
pi_messenger({ action: "join" })

# 2. Check current state
pi_messenger({ action: "swarm" })

# 3. Create task
pi_messenger({
  action: "task.create",
  title: "Add rate limiting to API endpoints",
  content: "Implement sliding window rate limiting with Redis"
})

# 4. Claim the task
pi_messenger({ action: "task.claim", id: "task-8" })

# 5. Reserve files
pi_messenger({
  action: "reserve",
  paths: ["src/api/", "src/middleware/rate-limit.ts"],
  reason: "task-8"
})

# 6. Spawn a reviewer to help
pi_messenger({
  action: "spawn",
  role: "Code Reviewer",
  persona: "Meticulous senior engineer",
  message: "Review rate limiting implementation for correctness and edge cases"
})

# 7. Report progress
pi_messenger({
  action: "task.progress",
  id: "task-8",
  message: "Implemented middleware with Redis backend"
})

# 8. Complete task
pi_messenger({
  action: "task.done",
  id: "task-8",
  summary: "Rate limiting middleware complete with tests"
})

# 9. Release files
pi_messenger({ action: "release" })
```

---

## 10. Best Practices

### Do's ✅
- **Always join first** with `pi_messenger({ action: "join" })`
- **Claim tasks** before working on them
- **Reserve files** before editing
- **Use `#memory`** for important decisions and knowledge
- **Use session channels** for temporary coordination
- **Release reservations** when done

### Don'ts ❌
- Don't work on tasks without claiming them first
- Don't edit files without reserving them
- Don't spam the feed with trivial updates
- Don't leave tasks in "claimed" state when you're done
- Don't forget to join the swarm in new sessions

---

## 11. Troubleshooting

### Common Issues

**"Agent not appearing in list"**
- Make sure you called `join`
- Check that you're in the same project directory
- Try `PI_MESSENGER_GLOBAL=1` for testing

**"Cannot claim task"**
- Task might already be claimed
- Check task status with `task.show`
- Use `task.ready` if task is blocked

**"Messages not delivering"**
- Make sure both agents have joined the same channel
- Use explicit `to: "AgentName"` or `to: "#channel"`

**Storage location issues**
- Check `ls -la .pi/messenger/` to see where data is stored
- Use `PI_MESSENGER_DIR` to control location

---

## Next Steps

1. Install the extension
2. Try the basic workflow in this document
3. Explore the `/messenger` overlay
4. Create your first task and spawn a subagent

Would you like me to create a **Quick Reference Card** or **Example Project Setup** next?

---

**Related Documentation:**
- `research/User-Guide-Collaborating-Agents-Extension.md`
- `research/model-overriding.md`
- `research/local-models-ollama-lmstudio.md`
