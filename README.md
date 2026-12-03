# Atlas of Insight

![Code License](https://img.shields.io/badge/code-Apache%202.0-blue)
![Knowledge License](https://img.shields.io/badge/knowledge-CC%20BY--SA%204.0-green)
![Docs](https://img.shields.io/badge/docs-MkDocs-blue)
![Notebook](https://img.shields.io/badge/notebook-Jupyter%20%26%20Python-orange)
![ADR](https://img.shields.io/badge/ADR-Decision%20Records-purple)

*From evidence to insight, from insight to principles.*

## Where observations become insights, insights become decisions, and decisions become principles.

**Atlas of Insight** is a living atlas of observations, experiments, architectural decisions, domain knowledge, and evolving design principles.

It combines executable notebooks, Architecture Decision Records (ADRs), structured documentation, and local AI tools into a cohesive knowledge system. Rather than treating AI as a source of truth, it uses local LLMs as collaborative tools for exploration, organization, retrieval, and continuous refinement grounded in evidence and experience.

---

## Vision

Knowledge should not remain trapped in isolated notes, ad-hoc experiments, or forgotten decisions.

```text
Observation
    ↓
Experiment
    ↓
Evidence
    ↓
Insight
    ↓
Decision (ADR)
    ↓
Principle
    ↓
Reusable Knowledge

```

---

## Philosophy

### Evidence Before Opinion

Insights should emerge from observations, measurements, experiments, and accumulated experience whenever possible.

### Insight Before Rules

Conventions, guidelines, and design patterns should evolve from validated insights rather than assumptions.

### Decisions Deserve Context

Architectural decisions are valuable only when their rationale, alternatives, evidence, and consequences are preserved.

### Knowledge Evolves

Principles are not immutable truths. They grow through experimentation, reflection, feedback, and accumulated experience.

### Human + AI Collaboration

Designed for both human comprehension and AI-assisted knowledge discovery, knowledge should be:

* **Discoverable**
* **Traceable**
* **Explainable**
* **Reproducible**
* **Reusable**

---

## Knowledge Layers

| Layer | Directory | Role |
| --- | --- | --- |
| **Principles** | `docs/principles/` | Long-lived design philosophies, conventions, and architectural beliefs (`customer_safety_first.md`, `naming_convention.md`, `escalation_boundaries.md`) |
| **Patterns** | `docs/patterns/` | Reusable approaches derived from repeated observations and validated implementations (`triage_routing_pattern.md`, `grounded_reply_pattern.md`) |
| **Glossary** | `docs/glossary/` | Shared and evolving vocabulary / ubiquitous language for humans and AI (`ticket_terms.md`, `support_glossary.md`) |
| **ADRs** | `docs/adr/` | Architecture Decision Records capturing *Context*, *Evidence*, *Decision*, *Alternatives*, and *Consequences* |
| **Notebooks** | `docs/notebooks/` | Executable evidence layer for SLA analysis, intent classification evaluation, response quality checks, and experiments |

---

## Intended Workflow

```text
Question
    ↓
Observation
    ↓
Investigation
    ↓
Notebook
    ↓
Evidence
    ↓
Insight
    ↓
ADR
    ↓
Principle
    ↓
Knowledge Atlas

```

Over time, isolated findings become reusable knowledge, and reusable knowledge becomes shared understanding.

---

## Quick Start: Getting Ready for Concept Brainstorming

Get the local environment and knowledge base to a point where you can start brainstorming concepts with your AI agent:

1. **Prepare local LLM runtime & models**
* Ensure Ollama is running on the host machine and pull the required embedding and chat/coding models (for example, `bge-m3` and your preferred LLM).
* Choose the chat/coding model from the host GPU:
* CPU-only or no usable GPU: begin with `qwen2.5:7b`.
* Discrete GPU or Apple Silicon: use `qwen2.5:7b`; add `qwen2.5-coder:14b` if memory and latency are acceptable.
* Intel Iris integrated GPU: try `gemma4:12b` for Plan mode and `gemma4:e4b` as a lighter fallback; use `qwen3.5:9b` for Act mode.


2. **Start services & attach to Dev Container**
* Start the container stack (`docker compose up -d --build`) and reopen/attach the workspace in the VS Code Dev Container.
* Verify Qdrant and MCP/local AI connectivity are healthy before starting design sessions.

3. **Configure Cline MCP access**
* Register the shared Qdrant memory server in Cline's `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "atlas-qdrant": {
      "type": "sse",
      "url": "http://mcp-qdrant:8000/sse",
      "disabled": false,
      "autoApprove": [
        "qdrant_find"
      ]
    }
  }
}
```

4. **Outline your initial concept in `docs/index.md**`
* Write rough bullet points in `docs/index.md` covering:
* What inquiry-handling problem you are solving and for whom
* Target channels, operational constraints, and non-goals
* Open questions or hypotheses you want to test





---

## First Instructions for the AI Agent

Start concept brainstorming with your agent by having it read the repository context first, challenge assumptions, and structure the rough idea rather than jumping straight into implementation:

Resolve the Atlas repository root first: it may be the opened repository itself, `atlas/`, or `code/atlas/`, depending on the workspace and development environment. The prompts below use paths relative to that root.

```text
Read README.md, docs/index.md, and existing files under docs/principles/, docs/glossary/, and docs/adr/.
Act as a collaborative sparring partner to refine the concept in docs/index.md:

1. Ask clarifying questions about goals, users, constraints, scope boundaries, and unknowns.
2. Identify ambiguities, contradictions, or unvalidated assumptions in the current idea.
3. Propose candidate options and trade-offs without locking in premature decisions.
4. Suggest what should be verified via notebooks/experiments versus captured as glossary terms or ADRs.

Do not write application code yet. Keep responses structured and concise.

```

Once the concept is clearer, move to the next step with a follow-up prompt—for example:

* **Glossary & Principles**: *"Summarize the agreed inquiry terms into `docs/glossary/` and draft candidate principles in `docs/principles/`."*
* **Experimentation**: *"List the top hypotheses to test in `docs/notebooks/` and what evidence would validate or refute each."*
* **Decision Recording**: *"Draft an ADR in `docs/adr/` for the key architectural choice we just narrowed down, including alternatives and consequences."*

---

## Asking the Agent When You Are Stuck

When you are unsure what instruction to give next during **Concept**, **Design**, or **Development**, ask the agent to inspect the current artifacts and propose the next step:

### 1. Concept Phase (Clarifying Direction & Scope)

> *"Resolve the Atlas repository root, then review `docs/index.md` and `docs/glossary/`. What critical questions are still unanswered before we can design a solution, and what is the smallest hypothesis we should test first in `docs/notebooks/`?"*

### 2. Design Phase (Bridging Evidence to ADRs & Principles)

> *"Check our latest findings in `docs/notebooks/` alongside `docs/adr/` and `docs/principles/`. Are any decisions still implicit or undocumented? Propose the top 3 next design actions—such as writing an ADR, defining a pattern, or clarifying boundaries—and ask which one I want to tackle first."*

### 3. Development Phase (Breaking Down & Validating Implementation)

> *"Based on `docs/adr/` and `docs/principles/`, inspect the current codebase and tests. What is the single next vertical slice we should implement or verify, what edge cases could violate our principles, and what should our step-by-step plan be before editing code?"*

---

## Local AI Ecosystem & Stack

Atlas of Insight runs with a local-first setup so knowledge and reasoning stay under local control:

* **Editor & Workflow**: VS Code, Dev Containers, Git, Continue, Jupyter Extension, Markdown
* **Documentation**: MkDocs Material
* **Experimentation**: Jupyter Notebook, Python / Kotlin Notebooks
* **Local AI & Retrieval**: Ollama, Open WebUI, Qdrant

Typical use cases include knowledge exploration, RAG retrieval, architecture review, documentation discovery, ADR analysis, principle refinement, and experiment review.

---

## Repository Structure

```text
atlas-of-insight/
├── .devcontainer/
│   └── devcontainer.json
├── .vscode/
│   ├── settings.json
│   ├── tasks.json
│   ├── launch.json
│   └── extensions.json
├── operations/
│   ├── ai_development_pipeline.md
│   └── setup_checklist.md
├── docs/
│   ├── index.md
│   ├── principles/
│   │   ├── customer_safety_first.md
│   │   ├── naming_convention.md
│   │   └── escalation_boundaries.md
│   ├── patterns/
│   │   ├── triage_routing_pattern.md
│   │   └── grounded_reply_pattern.md
│   ├── glossary/
│   │   ├── ticket_terms.md
│   │   └── support_glossary.md
│   ├── adr/
│   │   ├── adr_0001_confidence_escalation_threshold.md
│   │   ├── adr_0002_domain_first_ticket_model.md
│   │   └── adr_0003_pii_redaction_before_indexing.md
│   └── notebooks/
│       ├── response_latency_analysis.ipynb
│       ├── intent_classification_eval.ipynb
│       ├── faq_retrieval_precision.ipynb
│       └── escalation_rate_experiment.ipynb
├── scripts/
├── docker-compose.yml
├── mkdocs.yml
├── requirements.txt
├── README.md
├── NOTICE
├── LICENSE
└── LICENSE-docs

```

---

## Licensing

### Code & Infrastructure Assets

Licensed under the **Apache License 2.0** (source code, scripts, templates, Docker assets, automation, Dev Containers, and editor configurations).

* See `LICENSE` and https://www.apache.org/licenses/LICENSE-2.0

### Knowledge Assets

Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** (`README.md`, documentation, ADRs, principles, patterns, glossaries, notebooks, and research notes).

* See `LICENSE-docs` and https://creativecommons.org/licenses/by-sa/4.0/

---

## Maintainer

Developed and maintained by **jp-rad**.
