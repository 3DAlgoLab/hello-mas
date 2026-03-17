# Multi-Agent Testing Guide

## Step-by-Step Testing Instructions

### Step 1: Setup
```bash
cd experiment_1
pi
```

### Step 2: Test Individual Agents

**Test the Scout (lightweight agent):**
```
/run scout "Analyze the current task_manager.py and TODO.md files"
```

**Test Context Builder:**
```
/run context-builder "Build comprehensive context for implementing a task manager CLI"
```

**Test Planner:**
```
/run planner "Create a detailed implementation plan for the task manager"
```

### Step 3: Test Agent Chain

**Run a full pipeline:**
```
/chain scout "analyze current state" -> context-builder "build context from scout output" -> planner "create implementation plan"
```

### Step 4: Test Full Implementation

**Run the complete workflow:**
```bash
/chain scout "explore the codebase and requirements" -> context-builder "create detailed context and meta-prompt" -> planner "create comprehensive implementation plan" -> worker "implement the enhanced task manager" -> reviewer "review the implementation for quality and completeness"
```

### Step 5: Test the Application

After the agents work on it, test the final product:
```bash
python task_manager.py
# or run the enhanced version the agents create
```

## Expected Agent Behavior

- **Scout**: Should be fast and lightweight (uses Qwen model)
- **Other agents**: Should use the Grok model for high-quality reasoning
- **Reviewer**: Should catch issues and suggest fixes
- **Worker**: Should implement the actual code improvements

## Troubleshooting

- Check agent output for model usage
- Look in the chain directory for artifacts
- Use `/agents` to see all configured agents
- Check `~/.pi/agent/settings.json` for model configuration

---

**Ready to begin?** Start with Step 2 above.
