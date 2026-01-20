---
name: production-pipelines
description: strategies for building automated CI/CD pipelines for agents. Use this to implement "shift left" testing, staged validation, and evaluation-gated deployments.
---

# Production Pipelines for Agents

## Goal
[cite_start]Establish a disciplined pre-production process that trades manual uncertainty for automated confidence, ensuring no agent reaches users without passing rigorous quality and safety gates [cite: 3891-3893].

## The CI/CD Funnel (Shift Left)
[cite_start]Design your pipeline to catch errors as early and as cheaply as possible by following a structured three-phase workflow [cite: 3927-3929]:

### Phase 1: Pre-Merge Integration (CI)
* [cite_start]**Trigger:** Automatically runs when a developer opens a Pull Request (PR) [cite: 3930-3931].
* **Checks:**
    * [cite_start]Fast unit tests and code linting[cite: 3932].
    * [cite_start]**Agent Quality Evaluation:** Run the evaluation suite against key scenarios to ensure performance hasn't degraded [cite: 3936-3937].
* [cite_start]**Goal:** Act as a gatekeeper for the main branch to prevent performance pollution[cite: 3931, 3938].

### Phase 2: Post-Merge Staging (CD)
* [cite_start]**Trigger:** Runs after a change is merged into the main branch[cite: 3940].
* [cite_start]**Environment:** A high-fidelity replica of production[cite: 3941].
* **Tests:**
    * [cite_start]Resource-intensive load testing[cite: 3942].
    * [cite_start]Integration tests against live remote services[cite: 3942].
    * [cite_start]**Dogfooding:** Internal user testing to gather qualitative feedback[cite: 3943].

### Phase 3: Gated Production Deployment
* [cite_start]**Trigger:** Requires manual approval from a Product Owner (Human-in-the-Loop)[cite: 3947].
* [cite_start]**Goal:** Promote the exact validated artifact from staging to the live environment[cite: 3948].

## Core Automation Technologies
* [cite_start]**Infrastructure as Code (IaC):** Use tools like Terraform to ensure environments are identical, repeatable, and version-controlled[cite: 3968].
* [cite_start]**Testing Frameworks:** Utilize tools like Pytest to handle agent-specific artifacts, such as conversation histories and reasoning traces[cite: 3970].
* [cite_start]**Secrets Management:** Use dedicated services like Secret Manager to inject API keys at runtime instead of hardcoding them[cite: 3971].
