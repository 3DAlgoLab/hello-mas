**Yes, there is an orchestrator concept**, but it's **not fully automatic** like some other multi-agent frameworks (e.g. CrewAI, AutoGen, or LangGraph).

Here's the current state in `pi-subagents`:

## Current Orchestration Capabilities

### 1. **Chain Pattern** (Built-in Orchestrator)

This is the closest thing to orchestration currently available:

```typescript
{ chain: [
  { agent: "scout", task: "Analyze the request" },
  { agent: "context-builder", task: "Build context from {previous}" },
  { agent: "planner", task: "Create implementation plan" },
  { agent: "worker", task: "Implement based on {previous}" },
  { agent: "reviewer", task: "Review the implementation" }
]}
```

**How it works:**
- Sequential execution with data passing via `{previous}`
- You define the workflow structure
- Each step can override models, tools, output files, etc.

### 2. **What Doesn't Exist Yet**

There is **no built-in intelligent orchestrator** that:
- Takes a user request
- Automatically breaks it down
- Decides which agents to use
- Dynamically routes work

### 3. **How to Build an Orchestrator**

You can create one yourself. Here are the approaches:

#### **Option A: Create a "Supervisor" Agent** (Recommended)

Create an agent that acts as an orchestrator:

```yaml
# ~/.pi/agent/agents/supervisor.md
---
name: supervisor
description: Orchestrates tasks by breaking them down and delegating to specialized agents
model: xai/grok-4.20-beta-latest-reasoning
tools: read, subagent
thinking: high
---

You are a supervisor agent. Your job is to:
1. Analyze the user's request
2. Break it down into logical subtasks
3. Decide which specialized agents should handle each part
4. Use the subagent tool to delegate work
5. Synthesize the results
```

#### **Option B: Dynamic Chain Creation**

Use the management API to create chains dynamically based on the task.

---

## Would you like me to implement this?

I can help you create:

1. **A Supervisor Agent** that intelligently routes work
2. **A dynamic orchestration system** using the `subagent` tool
3. **An enhanced experiment** that demonstrates orchestration patterns

**Which direction would you like to go?**

**A.** Create a `supervisor` agent that analyzes requests and delegates
**B.** Build a more sophisticated orchestration framework
**C.** Enhance the current `experiment_1` with orchestration capabilities
**D.** Something else

Just tell me your preference and I'll implement it step by step.