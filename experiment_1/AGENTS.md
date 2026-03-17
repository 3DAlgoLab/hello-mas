# Experiment 1 - Multi-Agent Testing

This project tests the pi-subagents extension with custom model configuration.

## Agent Models Used

- **High-end reasoning** (`xai/grok-4.20-beta-latest-reasoning`):
  - context-builder, planner, researcher, reviewer, worker

- **Lightweight/fast** (`dpifactory/qwen/qwen3.5-35b-a3b`):
  - scout

## Project Context

We are building an enhanced Task Manager CLI in Python.
The current implementation is a basic skeleton that needs significant improvements.

**Primary Goal**: Test that the multi-agent system works correctly with the new model assignments.

**Success Criteria**:
1. Agents can communicate and pass information between each other
2. Different agents use their assigned models
3. The chain produces working, improved code
4. The reviewer provides useful feedback

## Testing Commands

See TESTING_GUIDE.md for detailed testing instructions.

---
*This file provides project-specific instructions for the AI coding agents.*
