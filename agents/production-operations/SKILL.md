---
name: production-operations
description: managing live agents through the Observe-Act-Evolve loop. Use this to maintain performance, manage unpredictable costs, and strategically improve agents based on production data.
---

# Production Operations for Agents

## Goal
[cite_start]Establish a continuous operational model that manages the inherent autonomy of agents, keeping them reliable, cost-effective, and safe as they interact with real-world users[cite: 4020, 4023].

## The Continuous Operational Loop
[cite_start]Unlike static services, agents require an integrated cycle of intervention [cite: 4023-4024]:

### 1. Observe (The Sensory System)
[cite_start]Gain deep insight into the agent's internal "thought process" using three pillars[cite: 4025, 4028]:
* [cite_start]**Logs:** Granular, factual records of every tool call, error, and decision[cite: 4029].
* [cite_start]**Traces:** Narrative threads that reveal the causal path of why an agent took a certain action[cite: 4030].
* [cite_start]**Metrics:** Aggregated reports on performance (latency), cost (token count), and operational health[cite: 4031].

### 2. Act (Tactical Reflexes)
[cite_start]Real-time levers to stabilize the system [cite: 4040-4041]:
* **Scaling:** Decouple logic from state. [cite_start]Use stateless, containerized services with externalized state management (e.g., Vertex AI Agent Engine's session service) to scale horizontally [cite: 4051-4053, 4057-4058].
* **Reliability:** Implement automatic retries with exponential backoff for failed calls. [cite_start]Ensure tools are **idempotent** to prevent duplicate actions (like double-charging) during retries [cite: 4062-4063].
* [cite_start]**Security Containment:** Use "circuit breakers" (feature flags) to instantly disable tools if a threat is detected [cite: 4070-4071].

### 3. Evolve (Strategic Improvement)
[cite_start]Proactively fix root causes identified in the "Observe" phase [cite: 4075-4076]:
* [cite_start]**Data-Driven Refinement:** Analyze production failures to create new, permanent test cases for your evaluation dataset [cite: 4097-4098].
* [cite_start]**Rapid Deployment:** Use an automated CI/CD pipeline to commit refined prompts, new tools, or updated guardrails and deploy them in hours or days rather than months [cite: 4085-4086].

## Optimization Levers
* [cite_start]**Speed:** Work in parallel and use smaller, efficient models for routine tasks[cite: 4061].
* [cite_start]**Cost:** Shorten prompts, use cheaper models for easy steps, and batch requests where possible[cite: 4064].
* [cite_start]**Granularity vs. Overhead:** Set a lower default log level (INFO) in production and use **dynamic sampling** (e.g., trace 10% of successes but 100% of errors) [cite: 3576-3578].
