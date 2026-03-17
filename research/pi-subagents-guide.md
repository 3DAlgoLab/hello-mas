# Step-by-Step Guide to Using pi-subagents Extension

The `pi-subagents` extension enables delegating tasks to specialized subagents, supporting single agents, sequential chains, parallel execution, TUI management, and async runs. Its source code is cloned in `ref/pi-subagents`.

## 1. Prerequisites
- Pi-coding-agent installed.
- For `researcher` agent: `pi install npm:pi-web-access`.

## 2. Installation Options

### Option A: Official Global Install (Recommended for Production)
```bash
pi install npm:pi-subagents
```
To uninstall:
```bash
npx pi-subagents --remove
```

### Option B: Local Development from Cloned Repo
1. Install dependencies:
   ```bash
   cd ref/pi-subagents
   npm install
   ```

2. Create project-local extension symlink (preserves edits in `ref/`):
   ```bash
   mkdir -p .pi/extensions
   ln -sf ../../ref/pi-subagents .pi/extensions/pi-subagents
   ```
   - Project-local `.pi/extensions/pi-subagents/index.ts` loads automatically.
   - Reload with `/reload` after edits.

3. Alternative: npm link for global dev:
   ```bash
   cd ref/pi-subagents
   npm link
   pi install npm:pi-subagents  # Links your local version globally
   ```

**Note:** Project extensions (`.pi/extensions/`) override global (`~/.pi/agent/extensions/`).

## 3. Verify Installation
Start `pi` in the project:
- `/agents` or **Ctrl+Shift+A** → Opens Agents Manager TUI (lists builtin agents like `scout`, `planner`).
- `/run scout "List files"` → Runs `scout` agent.

## 4. Core Usage

### Slash Commands (Interactive, Tab-Completion)
| Command | Example | Description |
|---------|---------|-------------|
| `/run` | `/run scout "analyze auth"` | Single agent. |
| `/chain` | `/chain scout "scan" -> planner` | Sequential (uses `{previous}` for later steps). |
| `/parallel` | `/parallel scout "frontend" -> scout "backend"` | Concurrent tasks. |
| `/agents` | `/agents` | TUI manager: browse/edit/create/launch. |
| Overrides | `/run scout[model=claude-3.5-sonnet,output=false] "task"` | Per-run config. |
| Background | `... --bg` | Async (check with `subagent_status`). |

### Tool Calls (Programmatic)
Use the `subagent` tool in responses:

**Single Agent:**
```
{ agent: "scout", task: "find bugs" }
```

**Chain:**
```
{ chain: [
  { agent: "scout", task: "gather context" },
  { agent: "planner" },  // Inherits {previous}
  { agent: "worker" }
], clarify: true }  // TUI preview (default)
```

**Parallel:**
```
{ tasks: [
  { agent: "scout", task: "frontend" },
  { agent: "scout", task: "backend" }
] }
```

**Async Chain:**
```
{ chain: [...], clarify: false, async: true }
```

**Variables:** `{task}` (original), `{previous}` (prior output), `{chain_dir}` (artifacts).

### Builtin Agents
| Agent | Role |
|-------|------|
| `scout` | Codebase recon. |
| `planner` | Planning. |
| `worker` | Implementation. |
| `reviewer` | Code review. |
| `context-builder` | Context gathering. |
| `researcher` | Web research (needs pi-web-access). |

## 5. Custom Agents
Create `.pi/agents/my-agent.md` (project) or `~/.pi/agent/agents/my-agent.md` (user):

```
---
name: coder
description: Code writer
model: claude-3.5-sonnet
tools: read,bash,edit,write
extensions:  # Optional: sandbox
skills: safe-bash
output: changes.md
defaultReads: plan.md
thinking: high
---
You write code surgically.
```

**Priority:** project > user > builtin.

## 6. Agents Manager TUI (Ctrl+Shift+A)
- **List:** Search, multi-select, run/parallel/clone/delete.
- **Detail:** Prompt, config, run history.
- **Edit:** Model/thinking/skills/prompt pickers.
- **Parallel Builder:** Multi-agent parallel setup.
- **New:** Templates (Scout, Planner, etc.).

## 7. Chains (.chain.md)
Reusable pipelines: `.pi/agents/my-chain.chain.md`

```
---
name: scout-plan
---
## scout
output: context.md
Gather context for {task}

## planner
reads: context.md
Plan based on {previous}
```

Run: `/run scout-plan "refactor auth"`

## 8. Advanced
- **Async Status:** `subagent_status({ id: "run-id" })`
- **Management:** `subagent({ action: "list" })`, `create`, `update`, `delete`.
- **Artifacts:** `{chain_dir}/` (24h TTL).
- **Recursion Guard:** Max depth 2 (env `PI_SUBAGENT_MAX_DEPTH`).

## 9. Troubleshooting
- No agents? Check `~/.pi/agent/extensions/pi-subagents/agents/` (builtins).
- Errors? `/reload`.
- Researcher fails? Install `pi install npm:pi-web-access`.

Full docs: `ref/pi-subagents/README.md`

Generated: 2026-03-16