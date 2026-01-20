---
name: agent-evaluation
description: methodologies for assessing agent capabilities, tool-use trajectories, and final response quality. Use this to implement automated testing and human-in-the-loop validation for agents.
---

# Agent Evaluation Frameworks

## Goal
[cite_start]Implement a multi-layered evaluation strategy that assesses not just the final answer, but the reasoning process (trajectory) and core capabilities of the agent [cite: 4147-4148].

## 1. Evaluating Trajectory (The "How")
* [cite_start]**Definition:** Assessing the sequence of steps (thoughts, tool calls, observations) the agent took to reach a conclusion [cite: 4214-4216].
* **Metrics:**
    * [cite_start]**Exact Match:** The agent's path perfectly mirrors the ideal reference trajectory (rigid) [cite: 4234-4235].
    * [cite_start]**In-Order Match:** The agent completed the core steps in the correct sequence, ignoring harmless extra steps (flexible) [cite: 4236-4237].
    * [cite_start]**Any-Order Match:** The agent performed all necessary actions, regardless of sequence [cite: 4238-4239].
    * [cite_start]**Tool Precision/Recall:** Did the agent call relevant tools and avoid irrelevant ones? [cite: 4243-4244].

## 2. Evaluating Final Response (The "What")
* [cite_start]**Definition:** Assessing the quality, relevance, and correctness of the final output provided to the user [cite: 4266-4267].
* **Mechanism:**
    * **Golden Datasets:** Compare output against manually curated "correct" answers.
    * [cite_start]**Autoraters (LLM-as-a-Judge):** Use a strong model to grade the response against specific criteria (e.g., "Is the tone helpful?", "Is the answer grounded in the context?") [cite: 4270-4271].

## 3. Assessing Capabilities
* **Benchmarks:** Use standard benchmarks to test fundamental skills before deployment:
    * [cite_start]**Tool Calling:** Berkeley Function-Calling Leaderboard (BFCL) to test tool selection accuracy[cite: 4158].
    * [cite_start]**Planning:** PlanBench to assess reasoning and multi-step logic[cite: 4158].

## 4. Human-in-the-Loop (HITL)
* [cite_start]**Purpose:** Calibrate automated metrics and assess subjective qualities like "creativity" or "nuance" that machines miss [cite: 4281-4283].
* **Methods:**
    * [cite_start]**Direct Assessment:** Experts score performance on specific tasks[cite: 4288].
    * [cite_start]**A/B Testing:** Compare the new agent version against the old one in production [cite: 4094-4096].
