# How the Management API works under the hood

## Architecture Overview

The Management API is implemented in the `pi-subagents` extension through a layered system:

### 1. **Entry Point** (`index.ts`)

When you call the `subagent` tool, the system first checks for an `action` parameter:

```typescript
if (params.action) {
    const validActions = ["list", "get", "create", "update", "delete"];
    if (!validActions.includes(params.action)) { ... }
    return handleManagementAction(params.action, params, ctx);
}
```

If an `action` is present, it **short-circuits** normal execution (single/chain/parallel) and routes to the management handler.

### 2. **Management Handler** (`agent-management.ts`)

The `handleManagementAction()` function acts as a router:

```typescript
export function handleManagementAction(
    action: ManagementAction, 
    params: ManagementParams, 
    ctx: ManagementContext
): AgentToolResult<Details> {
    switch (action) {
        case "list": return handleList(params, ctx);
        case "get": return handleGet(params, ctx);
        case "create": return handleCreate(params, ctx);
        case "update": return handleUpdate(params, ctx);
        case "delete": return handleDelete(params, ctx);
    }
}
```

### 3. **Discovery System** (`agents.ts`)

The system uses a **3-tier discovery system** with specific precedence:

- **Builtin agents**: `~/.nvm/.../pi-subagents/agents/*.md` (lowest priority)
- **User agents**: `~/.pi/agent/agents/*.md` (medium priority)  
- **Project agents**: `.pi/agents/*.md` (highest priority, searches up directory tree)

**Key functions:**
- `discoverAgents(cwd, scope)` - finds agents with scope filtering
- `discoverAgentsAll(cwd)` - finds everything for management operations
- `loadAgentsFromDir(dir, source)` - parses frontmatter from `.md` files

### 4. **File System Operations**

**Agent files are stored as:**
- Regular Markdown files with YAML frontmatter
- Format: `name.md` (e.g., `supervisor.md`)
- Location depends on `scope`: `"user"` or `"project"`

**Chain files are stored as:**
- `name.chain.md` (special extension)
- Contains structured chain definitions

### 5. **Serialization** (`agent-serializer.ts`, `chain-serializer.ts`)

**For agents:**
- Converts `AgentConfig` objects to YAML frontmatter + markdown body
- Only known fields are written in specific order
- Unknown fields go into `extraFields`

**For chains:**
- Uses a structured format with steps array
- Preserves the chain definition exactly

### 6. **Key Technical Details**

#### **Scope Resolution:**
```typescript
// Priority order (highest to lowest):
// 1. Project scope (in .pi/agents/)
// 2. User scope (in ~/.pi/agent/agents/)
// 3. Builtin scope (in the extension)
```

#### **File Operations Safety:**
- All validation happens **before** any filesystem mutation
- Uses atomic operations where possible
- Provides warnings for broken references (e.g., chains referencing deleted agents)

#### **Model Validation:**
- Checks if specified models exist in the current `modelRegistry`
- Issues warnings but doesn't block creation

#### **Skill Validation:**
- Verifies referenced skills exist
- Issues warnings for missing skills

### 7. **Data Flow**

```
User calls subagent tool 
    ↓
index.ts detects "action" parameter
    ↓
handleManagementAction() routes to specific handler
    ↓
discoverAgentsAll() finds existing definitions
    ↓
Validation layer (parseStepList, applyAgentConfig, etc.)
    ↓
Filesystem operations (read/write/delete)
    ↓
Return formatted result with warnings
```

### 8. **State Management**

- **No database** - everything is file-based
- **Immediate effect** - newly created agents are available instantly
- **Session isolation** - management operations affect the filesystem, not just the current session
- **Conflict resolution** - project scope overrides user scope overrides builtin

---

## Key Design Decisions

1. **File-based**: Makes it debuggable and works with git
2. **Declarative**: Agents are just markdown files with YAML
3. **Safe by default**: Validation before mutation
4. **Extensible**: Easy to add new management actions
5. **Scoped**: Allows both user-level and project-level agents

Would you like me to dive deeper into any specific part of this architecture? For example:
- How the frontmatter parsing works?
- The chain serialization format?
- Error handling and validation?
- The scoping/priority system in detail?