---
name: mcp-fundamentals
description: core architecture of the Model Context Protocol (MCP). Use this to understand Hosts, Clients, Servers, and the JSON-RPC communication layer.
---

# MCP Fundamentals

## Goal
[cite_start]Understand the Model Context Protocol (MCP) architecture to solve the "$N \times M$" integration problem, decoupling AI models from the specific implementation details of external tools[cite: 3342, 3348].

## Core Architectural Components

### 1. The Host (The Application)
* [cite_start]**Definition:** The container application (e.g., a desktop app, IDE, or agent platform) that manages the user experience and orchestrates tool usage [cite: 3353-3355].
* **Responsibilities:**
    * Creating and managing MCP clients.
    * Enforcing security policies and content guardrails.
    * Managing the user interaction lifecycle.

### 2. The Client (The Connector)
* [cite_start]**Definition:** A software component embedded within the Host that maintains a 1:1 connection with a specific Server[cite: 3356].
* **Responsibilities:**
    * Issuing commands to the server.
    * Receiving and processing responses or notifications.
    * [cite_start]Managing the session lifecycle[cite: 3357].

### 3. The Server (The Provider)
* [cite_start]**Definition:** A standalone program that exposes capabilities (Tools, Resources, Prompts) to the AI application[cite: 3358].
* **Responsibilities:**
    * **Tool Discovery:** Advertising what tools are available.
    * **Execution:** Receiving commands and running the actual logic/API calls.
    * [cite_start]**Formatting:** Returning standardized results to the client[cite: 3359].

## The Communication Layer

### Protocol: JSON-RPC 2.0
[cite_start]All communication is text-based and language-agnostic, relying on four standard message types [cite: 3396-3398]:
1.  **Requests:** Calls expecting a response (e.g., `tools/call`).
2.  **Results:** Successful responses containing data.
3.  **Errors:** Failure messages with codes and descriptions.
4.  [cite_start]**Notifications:** One-way messages requiring no response (e.g., logging) [cite: 3399-3402].

### Transport Mechanisms
* **stdio (Standard Input/Output):**
    * **Use Case:** Local, private tools.
    * **Mechanism:** The Host spawns the Server as a subprocess and communicates via standard I/O pipes. [cite_start]Best for accessing local files or scripts [cite: 3405-3406].
* **Streamable HTTP (SSE):**
    * **Use Case:** Remote or distributed tools.
    * [cite_start]**Mechanism:** Uses Server-Sent Events (SSE) for streaming responses, allowing connections to remote services over standard HTTP[cite: 3407].
