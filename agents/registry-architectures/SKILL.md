---
name: registry-architectures
description: strategies for managing tool and agent assets at scale. Use this to design discovery systems, implement curated lists, and facilitate cross-team reusability through Tool and Agent Registries.
---

# Registry Architectures

## Goal
[cite_start]Design systematic discovery and management layers for agentic assets to prevent redundant development and solve the discovery problem in large-scale ecosystems [cite: 4302-4303].

## 1. Tool Registry (The Asset Catalog)
* [cite_start]**Definition:** A centralized system that uses protocols like MCP to catalog every asset, from local functions to enterprise APIs[cite: 4304].
* **Usage Patterns:**
    * [cite_start]**Generalist Agents:** Access the full catalog, trading higher latency and lower accuracy for a broader scope of action[cite: 4306].
    * [cite_start]**Specialist Agents:** Use predefined, curated subsets of the registry to maintain high performance in specific domains[cite: 4306].
    * [cite_start]**Dynamic Agents:** Query the registry at runtime to dynamically adapt to and load new tools as they become available[cite: 4307].
* [cite_start]**Benefits:** Facilitates human discovery (preventing duplicate tool builds), enables security auditing, and provides product owners with a clear view of current capabilities[cite: 4308].

## 2. Agent Registry (The Expert Network)
* [cite_start]**Definition:** A management layer applied to agents using standardized formats like A2A Agent Cards[cite: 4312].
* [cite_start]**Usage:** Helps teams across an organization discover and reuse existing specialized agents built by other departments[cite: 4313].
* [cite_start]**Goal:** Lays the technical groundwork for automated agent-to-agent delegation and hierarchical scaling[cite: 4314].

## Decision Framework for Registries
Registries offer discovery and governance at the cost of maintenance overhead. [cite_start]Use this framework to decide when to build one [cite: 4315-4316]:

| Registry Type | Build When... |
| :--- | :--- |
| **Tool Registry** | [cite_start]Manual tool configuration becomes a bottleneck or security requires centralized, auditable access control[cite: 4318]. |
| **Agent Registry** | [cite_start]Multiple teams need to discover and reuse specialized agents across organizational boundaries without tight coupling[cite: 4319]. |

## Operationalizing the Mesh
* [cite_start]**Ontology:** Maintain a clear description and ontology of every tool and agent, including their specific requirements and capabilities[cite: 2094].
* [cite_start]**Performance Tracking:** Include performance metrics (e.g., success rate, latency) within the registry to allow agents to make data-driven decisions about which peer or tool to utilize [cite: 2094-2095].
