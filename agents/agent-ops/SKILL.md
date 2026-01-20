---
name: agent-ops
description: operationalization strategies for agents (AgentOps). Use this to manage internal/external tools, optimize agent "brain" prompts, and handle task decomposition.
---

# Agent Ops (AgentOps)

## Goal
[cite_start]Implement a robust framework for the efficient operationalization of agents, moving beyond simple prototypes to reliable production systems .

## Core Components
[cite_start]Successful AgentOps requires managing the following "agentic" dependencies[cite: 9239, 9290]:
* **Tool Management:** Coordinating internal and external tools and APIs.
* **Agent Brain Prompt:** Defining the core goal, profile, and instructions that drive the model.
* **Orchestration:** Managing the loops of reasoning and planning.
* **Memory:** Handling both short-term working memory (sessions) and long-term storage.
* **Task Decomposition:** Breaking complex user objectives into manageable sub-tasks.

## The Ops Relationship
[cite_start]AgentOps is a subcategory of **GenAIOps** and inherits best practices from its predecessors[cite: 9266, 9270]:
1. [cite_start]**DevOps:** Foundation for deterministic software, CI/CD, and version control [cite: 9277-9278].
2. [cite_start]**MLOps:** Management of non-deterministic models and data pipelines [cite: 9279-9280].
3. [cite_start]**PromptOps:** Versioning and optimization of the instruction sets [cite: 9282-9283].

## Production Best Practices
* [cite_start]**Observability (Traces):** Use "traces" to log the inner workings of an agent, including internal steps and tool calls, to facilitate debugging [cite: 9332-9333].
* [cite_start]**Feedback Loops:** Instrument your agent to capture human feedback (e.g., thumbs up/down) to calibrate performance and autoraters [cite: 9329-9330, 9500].
* [cite_start]**Hybrid Instrumentation:** Track both business-level KPIs (goal completion rate) and application telemetry (latency, errors) [cite: 9316-9317, 9321].
