---
name: agent-security-governance
description: comprehensive security layers for autonomous agents. Use this to implement system instructions as constitutions, multi-stage filtering, and continuous red-teaming.
---

# Agent Security & Governance

## Goal
[cite_start]Build trust and safety into the agentic lifecycle by implementing multi-layered defenses that manage risks unique to autonomous systems, such as rogue actions and data leakage [cite: 3994-3995].

## Core Risks of Autonomy
[cite_start]Autonomous agents make independent decisions, which introduces distinct security vulnerabilities [cite: 3996-3997]:
* [cite_start]**Prompt Injection:** Malicious users tricking agents into bypassing restrictions or performing unintended actions[cite: 3998].
* [cite_start]**Data Leakage:** Inadvertent exposure of sensitive or confidential information through agent responses or tool outputs[cite: 3999].
* [cite_start]**Memory Poisoning:** Corruption of future interactions by storing false or malicious information in the agent's long-term state[cite: 4000].

## The Three Layers of Defense

### 1. Policy Definition (The Constitution)
* [cite_start]**System Instructions (SIs):** Engineer clear policies for desired and undesired behavior directly into the agent's core instructions [cite: 4002-4003].
* **Scope Definition:** Explicitly define the boundaries of what the agent can and cannot do.

### 2. Enforcement Layer (Guardrails)
* [cite_start]**Input Filtering:** Use classifiers to analyze user prompts and block malicious intents before they reach the reasoning model[cite: 4005].
* [cite_start]**Output Filtering:** Run agent responses through safety filters to check for PII, toxic language, or policy violations before delivery [cite: 4009-4010].
* [cite_start]**HITL Escalation:** Program the system to pause and require human approval for high-risk or ambiguous actions, such as financial transactions or data deletion[cite: 4011].

### 3. Continuous Assurance (Testing)
* [cite_start]**Dedicated RAI Testing:** Use simulation agents and dedicated datasets to test for specific risks like bias (Parity evaluations) or harmful viewpoints (NPOV)[cite: 4014].
* [cite_start]**Proactive Red Teaming:** Actively attempt to break the system through creative manual testing and AI-driven adversarial simulations[cite: 4015].
* [cite_start]**Continuous Re-evaluation:** Trigger a full safety evaluation pipeline for every change made to the model or its instruction set [cite: 4012-4013].

## Secure Response Playbook
[cite_start]When a threat is detected in production, follow this sequence [cite: 4069-4070]:
1. [cite_start]**Contain:** Immediately stop the harm using "circuit breakers" or feature flags[cite: 4071].
2. [cite_start]**Triage:** Route suspicious requests to a human review queue to investigate impact[cite: 4072].
3. [cite_start]**Resolve:** Develop a permanent logic patch and deploy it through the automated CI/CD pipeline[cite: 4073].
