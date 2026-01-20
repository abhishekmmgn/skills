---
name: mcp-server-capabilities
description: extended MCP features beyond tools, including Resources (data access), Prompts (templates), and Sampling (server-initiated model calls). Use this to implement rich, two-way agent interactions.
---

# MCP Server Capabilities

## Goal
Leverage advanced MCP features to provide agents with direct data access, reusable prompt templates, and the ability to request completions or user input from the host.

## 1. Resources (Contextual Data)
* [cite_start]**Definition:** A server-side capability allowing the host application to read static data (logs, file contents, database records) directly [cite: 3580-3581].
* **Usage:** Use when the agent needs to "read" the state of the world rather than "act" on it.
* **Mechanism:**
    * **URI-Based:** Resources are identified by URIs (e.g., `file:///logs/error.txt`).
    * [cite_start]**Embedded vs. Linked:** Resources can be returned fully embedded in the tool result or as a link to be fetched separately [cite: 3530-3532].
* [cite_start]**Security Note:** Always validate resource URIs against an allowlist to prevent arbitrary file access[cite: 3583].

## 2. Prompts (Reusable Templates)
* [cite_start]**Definition:** Pre-defined prompt templates stored on the server that clients can retrieve and use [cite: 3585-3586].
* **Usage:** Use to standardize how agents interact with your tools (e.g., a "Bug Report" prompt that pre-fills the necessary context for the `create_ticket` tool).
* **Risk:** High risk of prompt injection. [cite_start]Clients should treat server-provided prompts as untrusted user input [cite: 3591-3592].

## 3. Sampling (Server-Initiated Intelligence)
* [cite_start]**Definition:** A capability that allows the **Server** to ask the **Client** (Host) to run an LLM completion [cite: 3594-3595].
* **Workflow:**
    1.  Tool needs complex reasoning (e.g., summarizing a massive log file it just fetched).
    2.  Server sends a `sampling/createMessage` request to the Client.
    3.  Client runs the model (potentially with human approval) and returns the text.
* [cite_start]**Benefit:** Offloads compute costs to the client and keeps API keys secure on the client side [cite: 3598-3599].

## 4. Elicitation (User Input)
* [cite_start]**Definition:** A mechanism for the Server to ask the Client to prompt the human user for input [cite: 3606-3607].
* **Usage:** Use for disambiguation (e.g., "Which project did you mean?") or required parameters that are missing.
* [cite_start]**Privacy:** Servers MUST NOT use elicitation to request sensitive information (passwords, API keys)[cite: 3610].
