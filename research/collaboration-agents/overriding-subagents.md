# Overriding Sub-Agents

## Overview
The capability to override sub-agents is a crucial control mechanism in the collaborating-agents system. This allows the parent orchestrator (SwiftFalcon) to interrupt, redirect, or completely replace ongoing sub-agent tasks when necessary.

## Key Mechanisms

### 1. Direct Interruption via `urgent: true`
When sending messages to agents with `urgent: true`, the recipient is immediately interrupted from their current task and must handle the message before continuing.

```typescript
agent_message({ 
  action: "send", 
  to: "AgentName", 
  message: "Critical update - stop current work", 
  urgent: true 
})
```

**Use cases:**
- Emergency redirection of resources
- Critical priority changes
- Error recovery scenarios
- Time-sensitive interventions

### 2. Task Override via New Subagent Spawn
The parent agent can spawn a new subagent with conflicting or higher-priority tasks, effectively overriding the previous sub-agent's work by:
- Assigning a different task focus
- Reallocating file/directory reservations
- Changing the working directory context

```typescript
subagent({ 
  action: "spawn", 
  type: "worker", 
  task: "New higher-priority task that supersedes previous work" 
})
```

### 3. Reservation Override
The `reserve`/`release` system allows parents to control file access:

**Overriding reservations:**
- Parent can force release all reservations via `agent_message({ action: "release" })`
- New reservations automatically conflict with existing ones
- Reserved paths are exclusive - only one agent can hold a reservation at a time

```typescript
// Release all reservations (overrides any active reservations)
agent_message({ 
  action: "release", 
  paths: [] // empty or omitted releases everything
})

// Reserve specific paths for new work
agent_message({ 
  action: "reserve", 
  paths: ["src/auth/", "models/user.ts"], 
  reason: "Critical auth refactor - overrides previous reservations" 
})
```

### 4. Agent Type Override
Different subagent types have different capabilities and priorities:

| Type | Purpose | Priority Level |
|------|---------|----------------|
| `worker` | General tasks | Standard |
| `scout` | Research/exploration | High (non-blocking) |
| `documenter` | Documentation | Medium |
| `reviewer` | Code review | High |

Switching subagent types mid-task can override previous work patterns.

## Critical Patterns

### Pattern 1: Emergency Stop
```typescript
// Parent immediately interrupts all agents
await agent_message({ action: "broadcast", message: "STOP - critical issue detected", urgent: true })
await agent_message({ action: "release" }) // Release all reservations
```

### Pattern 2: Task Redirection
```typescript
// Redirect a specific subagent to new work
await agent_message({ 
  action: "send", 
  to: "SubAgentName", 
  message: "Abandon current task. Begin: [new task description]",
  urgent: true 
})
```

### Pattern 3: Context Reset
```typescript
// Spawn a fresh subagent with clean context, effectively overriding previous work
await subagent({ 
  type: "worker", 
  task: "Complete re-analysis of the problem. Ignore previous findings." 
})
```

## Safety Considerations

1. **Data Loss Risk**: Urgent interruptions may cause incomplete work to be lost
2. **Race Conditions**: Multiple agents trying to reserve same paths creates conflicts
3. **State Consistency**: Ensure all agents acknowledge overrides before proceeding
4. **Rollback Capability**: Maintain version control for critical file changes

## Best Practices

1. **Communicate Clearly**: Always include explicit reason in urgent messages
2. **Release Before Reserve**: Clean up old reservations before making new ones
3. **Acknowledge Overrides**: Agents should confirm receipt of urgent directives
4. **Log All Overrides**: Maintain audit trail of override events for debugging

## Use Cases from Real Scenarios

### Scenario 1: Discovery of Critical Bug
```typescript
// Parent detects bug in sub-agent's output
await agent_message({ 
  action: "send", 
  to: "AmberAnchor", 
  message: "CRITICAL: Found race condition in current implementation. STOP and re-analyze approach.",
  urgent: true 
})
```

### Scenario 2: Requirement Change Mid-Task
```typescript
// Client changes requirements, parent overrides sub-agent work
await agent_message({ 
  action: "broadcast", 
  message: "REQUIREMENT CHANGE: New feature spec v2.0 supersedes previous work.",
  urgent: true 
})
```

### Scenario 3: Resource Contention Resolution
```typescript
// Two agents fighting for same files, parent resolves conflict
await agent_message({ 
  action: "send", 
  to: "SubAgentA", 
  message: "Release src/auth/ - SubAgentB has higher priority task.",
  urgent: true 
})
```

## Summary

Overriding sub-agents is the parent orchestrator's primary control mechanism for:
- **Emergency intervention** (urgent: true messages)
- **Resource reallocation** (reservation system)
- **Task redirection** (new spawn assignments)
- **Context management** (type switching, working directory changes)

This capability ensures the system remains responsive to changing requirements and can recover from errors or deadlocks.

---
*Document created: 2026-03-16*
*Source: Collaborating-Agents System Documentation*
