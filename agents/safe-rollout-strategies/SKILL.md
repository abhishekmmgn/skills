---
name: safe-rollout-strategies
description: techniques for de-risking agent releases. Use this to implement Canary, Blue-Green, and A/B testing strategies while leveraging GitOps for reliable rollbacks.
---

# Safe Rollout Strategies

## Goal
[cite_start]Minimize business risk during deployment by releasing agent changes incrementally and maintaining the ability to revert instantly to a known-good state [cite: 3973-3974].

## Release Patterns

### 1. Canary Deployment
* [cite_start]**Workflow:** Start by routing 1% of user traffic to the new agent version[cite: 3979].
* [cite_start]**Focus:** Monitor closely for prompt injections, unexpected tool usage, or high error rates[cite: 3979].
* [cite_start]**Action:** Gradually scale up to 100% or roll back instantly if issues are detected[cite: 3980].

### 2. Blue-Green Deployment
* [cite_start]**Workflow:** Maintain two identical production environments ("Blue" for current live, "Green" for new)[cite: 3981].
* **Action:** Switch traffic instantly to "Green" once validated. [cite_start]If production-only bugs emerge, switch back to "Blue" for zero-downtime recovery [cite: 3981-3982].

### 3. A/B Testing
* [cite_start]**Workflow:** Run two agent versions simultaneously for different user segments[cite: 3983].
* [cite_start]**Focus:** Compare versions based on real-world business metrics—like goal completion or conversion—to make data-driven release decisions[cite: 3983].

### 4. Feature Flags
* [cite_start]**Workflow:** Deploy the code to production but keep it hidden behind a toggle[cite: 3985].
* [cite_start]**Action:** Enable the new capability dynamically for specific users or teams to test in the "wild" before a general release[cite: 3985].

## The Production "Undo" Button
Rigorous **versioning** is the foundation of safe rollouts. [cite_start]You must version every component[cite: 3986]:
* **Code and Prompts:** Core logic and instruction sets.
* **Model Endpoints:** Specific foundation model versions.
* **Tool Schemas:** API definitions and parameter requirements.
* **Memory Structures:** How the agent stores state.

## GitOps Workflow
[cite_start]Treat your repository as the single source of truth for your deployment history[cite: 3988]:
* [cite_start]**Deploy:** Every deployment should be triggered by a git commit[cite: 3988].
* [cite_start]**Rollback:** Every rollback should be a simple `git revert`[cite: 3988].
