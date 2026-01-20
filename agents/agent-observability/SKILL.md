---
name: agent-observability
description: strategies for agent observability (logging, tracing, metrics). Use this to instrument agents for debugging, performance tracking, and quality assurance.
---

# Agent Observability Strategies

## Goal
[cite_start]Move beyond simple monitoring ("Is it running?") to deep observability ("How is it thinking?"), enabling the diagnosis of complex failures in non-deterministic systems [cite: 5656-5658].

## The Three Pillars of Observability

### 1. Structured Logging (The Diary)
* [cite_start]**Definition:** Immutable, timestamped records of discrete events [cite: 5691-5693].
* [cite_start]**Best Practice:** Use structured JSON logs to capture the full context: prompt/response pairs, intermediate reasoning (Chain of Thought), and tool inputs/outputs [cite: 5704-5705].
* [cite_start]**Pattern:** Record the *intent* before an action and the *outcome* after to distinguish between decision failures and execution failures [cite: 5736-5737].

### 2. Distributed Tracing (The Narrative)
* [cite_start]**Definition:** A visual "yarn" connecting individual log entries (spans) into a single end-to-end task execution [cite: 5742-5743].
* **Usage:** Essential for root cause analysis. [cite_start]It reveals if a bad final answer was caused by a retrieval failure (RAG), a tool error, or an LLM hallucination [cite: 5751-5752].
* [cite_start]**Standard:** Use OpenTelemetry to link spans across services [cite: 5758-5761].



### 3. Metrics (The Scorecard)
Aggregated data points for tracking health over time. Separate these into two dashboards:

#### System Metrics (Operational Health)
* **Audience:** SREs / DevOps.
* [cite_start]**Key Metrics:** P99 Latency, Error Rate (traces with `error=true`), Token Consumption, and API Cost per Run [cite: 5814-5827].

#### Quality Metrics (Decision Health)
* **Audience:** Product / Data Science.
* **Key Metrics:**
    * **Trajectory Adherence:** Did the agent follow the ideal path?
    * **Hallucination Rate:** Frequency of ungrounded statements.
    * [cite_start]**Task Completion Rate:** Percentage of traces reaching a "success" state [cite: 5840-5846].

## Operational Best Practices
* [cite_start]**Dynamic Sampling:** To save costs, log 100% of errors but only sample 10% of successful traces in production [cite: 5880-5882].
* [cite_start]**PII Redaction:** Integrate PII scrubbing directly into the logging pipeline to sanitize user inputs before storage [cite: 5875-5876].
