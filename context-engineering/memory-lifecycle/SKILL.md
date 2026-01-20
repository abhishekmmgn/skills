---
name: gemini-memory-lifecycle
description: strategies for the agent memory lifecycle (Extraction, Consolidation, Retrieval). Use this to implement long-term learning and personalization beyond a single session.
---

# Gemini Memory Lifecycle Strategies

## Goal
Transform transient conversation data into persistent, high-value "Memories" that allow the agent to learn about the user over time, creating a personalized experience.

## The Core Lifecycle (ETL for Agents)

### 1. Extraction (Signal vs. Noise)
* [cite_start]**Concept:** Use an LLM to scan the raw session logs and extract only "meaningful" information, discarding pleasantries and filler [cite: 1730-1731].
* **Method:** Define "Topic Definitions" (e.g., User Preferences, Goals, Facts). [cite_start]If the data doesn't fit a topic, do not create a memory [cite: 1691-1692].
* **Technique:**
    * [cite_start]**Schema-Based:** Extract specific fields (e.g., `{"food_preference": "vegan"}`) [cite: 1740-1741].
    * [cite_start]**Natural Language:** Extract atomic statements (e.g., "The user prefers window seats") [cite: 1534-1535].

### 2. Consolidation (The Gardener)
* **Concept:** "Self-editing" the knowledge base. [cite_start]New information must be merged with old information to prevent contradictions and duplicates [cite: 1693-1694].
* **Operations:**
    * [cite_start]**Create:** If the insight is novel[cite: 1824].
    * [cite_start]**Update:** If the insight refines existing knowledge (e.g., "User likes spicy food" -> "User likes *mildly* spicy food")[cite: 1823].
    * [cite_start]**Delete/Invalidate:** If the new info contradicts old info, remove the stale memory[cite: 1825].

### 3. Retrieval (Finding Context)
* **Concept:** Fetching the right memory at the right time.
* **Scoring Dimensions:** Do not rely on Semantic Similarity alone. Use a **Blended Score**:
    1.  [cite_start]**Relevance:** Vector similarity to the current query[cite: 2019].
    2.  [cite_start]**Recency:** Favor newer memories over older ones[cite: 2020].
    3.  [cite_start]**Importance:** Weight memories based on their significance (defined at generation time)[cite: 2021].

## Memory Types

### Declarative Memory ("Knowing What")
* [cite_start]**Definition:** Facts, figures, and user details (e.g., "My anniversary is October 26th") [cite: 1544-1546].
* [cite_start]**Storage:** Best stored in **Vector Databases** (for semantic search) or **Knowledge Graphs** (for relationship mapping) [cite: 1569-1571].

### Procedural Memory ("Knowing How")
* **Definition:** Strategies and workflows. [cite_start]The agent remembers *how* it successfully solved a problem in the past [cite: 1548-1550].
* [cite_start]**Application:** Used to inject a "playbook" of successful steps into the prompt for complex tasks[cite: 2171].

## Best Practices
* **Asynchronous Generation:** Memory generation is expensive. Always run the Extraction and Consolidation steps in the **background** after the agent has responded to the user. [cite_start]Never block the user interface [cite: 1998-1999].
* **Provenance:** Track the "Source Reliability" of every memory. [cite_start]A memory derived from explicit user input ("I am vegan") is higher trust than one inferred from conversation ("User asked about salads") [cite: 1853-1854].
