---
name: tooling-strategies
description: decision matrix for agent tools. Use this to choose between Extensions, Functions, and Data Stores based on security, execution location, and data type.
---

# Gemini Tooling Strategies

## Goal
[cite_start]Select the correct tool type to bridge the gap between the model's internal knowledge and the external world [cite: 2378-2379].

## Tool Types & Decision Matrix

### 1. Extensions (Agent-Side Execution)
* [cite_start]**Definition:** A standardized bridge to an API where the **Agent** manages the execution using examples to learn how to call the endpoint [cite: 2482, 2498-2501].
* **Best For:**
    * When you want the agent to control interactions with API endpoints.
    * Leveraging native pre-built Extensions (e.g., Code Interpreter, Vertex Search).
    * [cite_start]Multi-hop planning where the agent needs full autonomy[cite: 2855].
* [cite_start]**Mechanism:** The agent uses examples to learn how to call the API and executes it automatically[cite: 2500].

### 2. Functions (Client-Side Execution)
* [cite_start]**Definition:** The model generates the *parameters* for a function, but your **Client Application** executes the code[cite: 2611].
* **Best For:**
    * [cite_start]**Security:** Handling sensitive credentials (API keys) that you don't want to share with the model[cite: 2701].
    * [cite_start]**Control:** When you need to transform data *before* giving it back to the agent (e.g., filtering a huge JSON response)[cite: 2620].
    * [cite_start]**Timing/Order:** For batch operations or human-in-the-loop reviews[cite: 2616].
* [cite_start]**Flow:** Model -> Returns JSON -> Client executes Code -> Client returns result to Model [cite: 2698-2699].

### 3. Data Stores (Retrieval/RAG)
* [cite_start]**Definition:** A read-only connection to structured or unstructured data sources (PDFs, Websites, Databases) that converts documents into vector embeddings [cite: 2777-2778].
* **Best For:**
    * **Grounding:** Preventing hallucinations by anchoring responses in your private data.
    * [cite_start]**Dynamic Knowledge:** Accessing information that changes frequently or isn't in training data (e.g., internal policies, financial spreadsheets)[cite: 2855].
* [cite_start]**Mechanism:** Uses Vector Search (Embeddings) to find relevant chunks of text and injects them into the context window [cite: 2808-2810].

## Summary Table
| Feature | Extensions | Functions | Data Stores |
| :--- | :--- | :--- | :--- |
| **Execution** | Agent-Side | Client-Side | Agent-Side (Retrieval) |
| **Primary Use** | APIs & Actions | Custom Logic & Security | RAG & Knowledge |
| **Control** | Platform-Managed | Developer-Managed | Platform-Managed |
