# Atlas of Insight: Project Concept & System Vision

![Code License](https://img.shields.io/badge/code-Apache%202.0-blue)
![Knowledge License](https://img.shields.io/badge/knowledge-CC%20BY--SA%204.0-green)
![Docs](https://img.shields.io/badge/docs-MkDocs-blue)
![Status](https://img.shields.io/badge/status-template-lightgrey)

> *From evidence to insight, from insight to principles — and into working code.*

!!! info "📌 Role of This Document (Shared Starting Point for Humans & AI Agents)"
    - **Purpose**: Defines the project-specific problem statement, target users, scope, and success criteria for the **Atlas of Insight** instance built in this repository.
    - **Platform Protocol**: Follow `operations/ai_development_pipeline.md` for environment topology, Qdrant MCP (`atlas_of_insight`) memory conventions, and GitHub Copilot / Cline collaboration rules.
    - **Agent Directive**: GitHub Copilot and Cline must check alignment with the goals, constraints, and success criteria defined here before making design, experiment, or implementation decisions.
    - **Working Language**: Feel free to fill out this template and converse with your AI agents in whichever language your team prefers.

> **Workspace paths**: Resolve the Atlas repository root as the directory containing `README.md`, `docs/`, `src/`, and `tests/`. Depending on the environment, it may be the opened repository itself, `atlas/`, or `code/atlas/`. Paths in this document are relative to that root.

---

## 0. First Prompts to Ask Your AI Agent (Template Starter)

Since this repository is a template, start by asking your agent to review the draft template, challenge assumptions, and help shape the **Atlas of Insight** inquiry-handling concept before writing code:

### Starter Prompt 1: Initial Concept Sparring (Inquiry Handling Example)
```text
Resolve the Atlas repository root, then read README.md, docs/index.md, and operations/ai_development_pipeline.md.
Act as a collaborative sparring partner to help me shape this Atlas of Insight inquiry-handling assistant for customer support:

1. Ask clarifying questions about inquiry channels, ticket types, SLA targets, escalation rules, and sensitive data (PII).
2. Point out gaps, edge cases, or unvalidated assumptions in the draft concept.
3. Propose concrete options and trade-offs (e.g., retrieval strategy, confidence thresholds, human-in-the-loop review) without locking in premature decisions.
4. Recommend what hypotheses we should test first in docs/notebooks/poc_feasibility.ipynb before writing application code.

```

### Starter Prompt 2: Turning Brainstorming into Structured Layers

```text
Based on our discussion so far, help me populate docs/index.md for Atlas of Insight and suggest:
1. Key domain terms to define in docs/glossary/ (e.g., ticket, triage, escalation, SLA, grounded response).
2. Candidate design principles or non-functional requirements for docs/principles/.
3. Which architectural choices warrant an ADR in docs/adr/.

```

---

## 1. Background & Problem Statement (Observation / Problem)

### 1.1 Current Observations & Pain Points (Why)

* *[Example: Support policies, refund rules, and product FAQs change frequently, creating a risk of citing outdated procedures during inquiry handling.]*
* *[Example: Looking up relevant past tickets, policy clauses, and troubleshooting steps for complex or ambiguous inquiries takes too long and relies on tribal knowledge.]*

### 1.2 Target Users & Scenarios (Who & When)

* **Primary Users**: *[Example: Customer support agents, tier-1/tier-2 inquiry specialists, operations leads]*
* **Usage Scenarios**: *[Example: Triaging incoming inquiries, drafting grounded responses with policy citations, or deciding when to escalate to a human specialist]*

---

## 2. Project Goals & Success Criteria (Vision & Success Criteria)

### 2.1 Target State (What)

* *[Example: Build a local-first Atlas of Insight inquiry-handling assistant using Qdrant and Ollama that retrieves up-to-date support policies, surfaces similar past cases or relevant help articles, drafts grounded responses, and flags uncertain cases for human escalation.]*

### 2.2 Success Criteria & Verification Metrics (Measured as Evidence)

Define quantitative or qualitative targets to evaluate in Phase 0 (`docs/notebooks/`) and automated tests:

| Aspect | Target / Acceptance Threshold | Verification Method |
| --- | --- | --- |
| **Policy Retrieval Accuracy** | Retrieve only currently effective policies (`status: active`) by default and avoid citing superseded rules | Jupyter PoC / `pytest` |
| **Reference & FAQ Relevance** | Surface relevant support articles, troubleshooting guides, or past cases within Top-K results for ambiguous inquiries | Jupyter PoC (ranking evaluation) |
| **Escalation & Tool Selection** | Route inquiries to the right retrieval tools and trigger escalation when confidence is low or policy rules require it | Jupyter PoC / integration tests |
| **Response Latency** | Complete retrieval and draft/triage generation per inquiry within the target SLA budget | Execution latency logs |

---

## 3. System Scope & Core Features (Scope)

### 3.1 In Scope (Feature Units)

Define feature units that Cline can break down into detailed designs (`docs/details/`) and implement in `src/`:

1. **`ingest` (Knowledge Ingestion & Indexing)**
* Index versioned support policies and rules (`docs/knowledge/policies/`) with effective date and status metadata
* Index FAQs, runbooks, or historical inquiry references (`docs/knowledge/catalog/`) with clean metadata


2. **`retrieval_tools` (Domain Retrieval Tools)**
* Policy lookup tool supporting active-status filtering and point-in-time historical queries
* Reference / FAQ / similar-case search tool returning Top-K ranked candidates


3. **`triage_and_draft_agent` (Inquiry Triage, Drafting & Escalation)**
* Tool-calling workflow (e.g., via Ollama `qwen2.5:7b`) that gathers evidence, drafts a grounded response or triage summary, and indicates escalation need


4. **`interface` (User Interface / Integration)**
* *[Example: CLI tool, HTTP API endpoint, or Open WebUI / support-desk integration]*



### 3.2 Out of Scope (Non-Goals)

* *[Example: Sending sensitive customer data or PII to external cloud LLM APIs (keep inference and vector storage local)]*
* *[Example: Autonomous external actions such as issuing refunds, modifying accounts, or sending unreviewed replies to customers without human approval]*

---

## 4. Draft Architecture & Data Flow

```mermaid
flowchart LR
    Inquiry["Incoming Inquiry<br/>(Question / Ambiguous Request)"] --> Agent["Inquiry Triage & Draft Agent<br/>(Ollama: qwen2.5:7b)"]
    Agent -- "Tool Calling" --> ToolPolicy["Policy Lookup Tool<br/>(Effective Date / Status Filter)"]
    Agent -- "Tool Calling" --> ToolRef["FAQ / Case Retrieval Tool<br/>(Top-K Similarity Search)"]
    ToolPolicy --> Qdrant[("Qdrant<br/>(bge-m3: 1024-dim)")]
    ToolRef --> Qdrant
    Qdrant --> Agent
    Agent --> Output["Grounded Draft / Triage / Escalation Flag"]

```

---

## 5. Technical Hypotheses & Verification Plan (Phase 0: Jupyter PoC)

List hypotheses to validate in `docs/notebooks/poc_feasibility.ipynb` before locking in ADRs and design principles:

* [ ] **Hypothesis 1**: Does `bge-m3` embedding retrieval return relevant FAQs, runbooks, or past inquiry references within Top-K for phrased or ambiguous customer questions?
* [ ] **Hypothesis 2**: Can `qwen2.5:7b` reliably distinguish policy/rule checks from FAQ/reference lookups and invoke the appropriate tools?
* [ ] **Hypothesis 3**: Do Qdrant payload filters (`status == "active"` and `effective_from` / `effective_to` ranges) enforce policy version accuracy as expected?

---

## 6. Navigation

* **Setup & Health-Check Checklist**: `operations/setup_checklist.md`
* **AI Development Pipeline & Protocol**: `operations/ai_development_pipeline.md`
* **Design Principles & Non-Functional Requirements**: `docs/principles/`
* **Architecture Decision Records**: `docs/adr/`
* **Experiments & Evidence Notebooks**: `docs/notebooks/`
