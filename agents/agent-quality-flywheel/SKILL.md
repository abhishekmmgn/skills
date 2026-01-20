---
name: agent-quality-flywheel
description: operational strategy for continuous agent improvement. Use this to implement the "Flywheel" lifecycle: Define Quality, Instrument, Evaluate, and Architect Feedback Loops.
---

# Agent Quality Flywheel

## Goal
[cite_start]Establish a self-reinforcing operational loop that turns production data into actionable insights, driving continuous improvement of agent reliability and trust [cite: 5921-5926].



## The Four Steps of the Flywheel

### 1. Define Quality (The Target)
* **Action:** Establish concrete targets based on the Four Pillars of Quality: Effectiveness, Cost-Efficiency, Safety, and User Trust.
* [cite_start]**Purpose:** Align evaluation efforts with true business value rather than abstract ideals [cite: 5939-5941].

### 2. Instrument for Visibility (The Foundation)
* **Action:** Instruct agents to produce structured **Logs** (the diary) and end-to-end **Traces** (the narrative).
* **Purpose:** Generate the rich evidence needed to measure the quality pillars. [cite_start]You cannot manage what you cannot see [cite: 5942-5944].

### 3. Evaluate the Process (The Engine)
* **Action:** specific judgment frameworks to assess both the final **Output** and the internal **Reasoning Process**.
* [cite_start]**Mechanism:** Use a hybrid engine of scalable **LLM-as-a-Judge** systems for speed and **Human-in-the-Loop (HITL)** for the "gold standard" ground truth [cite: 5945-5947].

### 4. Architect the Feedback Loop (The Momentum)
* **Action:** Convert production failures into permanent regression tests.
* **Workflow:** When a failure is captured and annotated, programmatically add it to the "Golden" Evaluation Set.
* [cite_start]**Result:** Every failure makes the system smarter, preventing regression and driving relentless improvement [cite: 5948-5950].

## Core Principles for Trustworthy Agents

### 1. Evaluation is an Architectural Pillar
* **Concept:** Do not treat quality as a final QA phase. [cite_start]Design agents to be "evaluatable-by-design," instrumented with telemetry ports from the first line of code [cite: 5957-5961].

### 2. The Trajectory is the Truth
* **Concept:** The final answer is just the last sentence of a long story. [cite_start]To understand success or failure, you must analyze the end-to-end "thought process" (Process Evaluation) [cite: 5962-5965].

### 3. The Human is the Arbiter
* **Concept:** Automation (LLM judges) is for scale; humanity is for truth. [cite_start]Humans must define the rubric, validate nuanced outputs, and make the final judgment on safety and fairness [cite: 5966-5968].
