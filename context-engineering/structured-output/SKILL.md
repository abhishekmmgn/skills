---
name: gemini-structured-output
description: strategies for forcing Gemini to output valid structured data (JSON/XML). Use this for data extraction, API integrations, and creating machine-readable responses.
---

# Gemini Structured Output Strategies

## Goal
Generate reliable, machine-readable output (JSON/XML) for application integration, minimizing parsing errors and hallucinations.

## Core Techniques

### 1. Enforcing JSON Output
* **Concept:** Explicitly instruct the model to return a specific data format rather than free text.
* **Benefits:**
    * [cite_start]**Consistency:** Returns data in the same style every time[cite: 849].
    * [cite_start]**Focus:** Forces the model to stick to the requested data, reducing "chatter"[cite: 850].
    * [cite_start]**Reduced Hallucinations:** The strict structure limits the model's ability to invent unverifiable text[cite: 847].
* **Example Prompt:**
    > [cite_start]"Classify the following review. Return valid JSON only: { 'sentiment': 'POSITIVE' | 'NEGATIVE', 'score': number }" [cite: 246-260].

### 2. Working with Schemas (Input & Output)
* [cite_start]**Input Blueprints:** You can provide a **JSON Schema** as *input* to give the model a "blueprint" of the expected data[cite: 872].
* [cite_start]**Mechanism:** This defines expected fields (e.g., `release_date`), data types (e.g., `string`, `float`), and descriptions, helping the model understand relationships between data points [cite: 873-874].
* **Example Schema Definition:**
    ```json
    {
      "type": "object",
      "properties": {
        "name": { "type": "string", "description": "Product name" },
        "price": { "type": "number", "format": "float" }
      }
    }
    ```

### 3. Handling Truncation (JSON Repair)
* **The Problem:** JSON is verbose. [cite_start]If the output hits the token limit, the JSON object may be cut off (missing closing braces), making it invalid [cite: 861-863].
* **The Solution:**
    * **Increase Token Limit:** Ensure the `max_tokens` setting is high enough for the data structure.
    * [cite_start]**Use Tools:** Implement a library like `json-repair` in your application pipeline to automatically close broken tags and fix malformed objects [cite: 864-865].

## Decision Matrix: Text vs. Structured
| Task Type | Recommended Format |
| :--- | :--- |
| **Creative Writing** | Plain Text / Markdown |
| **Data Extraction** | JSON |
| **Categorization/Ranking** | JSON |
| **Code Generation** | Markdown Code Blocks |
