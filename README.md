# Agentic AI Lab

## Overview
This project demonstrates the implementation of Agentic AI systems across multiple stages, starting from rule-based agents to multi-step planning agents.

---

## Day 1: Rule-Based Agent
- Implemented a simple agent using keyword matching.
- Pipeline: Input → Decision → Action
- Supports greeting, calculation, and date.

---

## Day 2: Tool-Using Agent
- Introduced modular tools in `tools.py`.
- Agent selects appropriate tool based on intent.
- Demonstrates function calling and modular design.

---

## Day 3: LLM-Based Agent
- Replaced rule-based decision with simulated LLM decision-making.
- Agent decides which tool to use dynamically.
- Added logging for input, tool selection, and output.

---

## Day 4: Multi-Step Planning Agent
- Implemented task decomposition.
- Agent breaks tasks into steps:
  - Extract numbers
  - Calculate average
  - Summarize result
- Shows intermediate outputs for each step.

---

## Key Learnings
- Agent architecture design
- Tool abstraction and modular programming
- Planning and sequential execution
- Transition from rule-based to intelligent systems