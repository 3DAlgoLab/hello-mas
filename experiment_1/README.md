# Experiment 1: Multi-Agent Testing Project

This folder tests the multi-agent system with the custom models we configured:
- High-end tasks: `xai/grok-4.20-beta-latest-reasoning`
- Lightweight tasks: `dpifactory/qwen/qwen3.5-35b-a3b`

## Project Goal

Create a simple **Task Manager** CLI application in Python with the following features:
- Add tasks with priority and due dates
- List tasks (filtered by status/priority)
- Mark tasks as complete
- Save/load tasks from JSON file

## Testing the Multi-Agent Chain

We'll test the full agent pipeline:
1. **Scout** → Analyze current codebase
2. **Context Builder** → Build comprehensive context
3. **Planner** → Create implementation plan
4. **Worker** → Implement the solution
5. **Reviewer** → Review and fix issues

## Quick Start

```bash
cd experiment_1
pi
```

Then try these commands:
- `/run scout "analyze current codebase"`
- `/chain scout "analyze" -> context-builder "build context" -> planner "create plan"`
- Or use the full pipeline

---

**Next Step**: Follow the instructions below to test the multi-agent system.
