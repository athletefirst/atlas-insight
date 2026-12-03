# Atlas of Insight × AI-Driven Development Platform: Looping from Observation and Experimentation to Design and Implementation via Qdrant MCP Shared Memory

![Code License](https://img.shields.io/badge/code-Apache%202.0-blue)
![Knowledge License](https://img.shields.io/badge/knowledge-CC%20BY--SA%204.0-green)
![Docs](https://img.shields.io/badge/docs-MkDocs-blue)
![Notebook](https://img.shields.io/badge/notebook-Jupyter%20%26%20Kotlin-orange)
![ADR](https://img.shields.io/badge/ADR-Decision%20Records-purple)

*From evidence to insight, from insight to principles — and into working code.*  
**Where observations become insights, insights become decisions (ADRs), decisions become principles, and autonomous agents turn them into working implementation.**

!!! info "📌 Purpose of This Document (For Both Humans & AI Agents)"
    - **For Developers (Humans)**: Setup and operations guide combining the **Atlas of Insight** knowledge system (MkDocs / Jupyter / ADR) with a local-first AI stack (Host Ollama + Docker Compose with Dev Container, Qdrant, FastMCP, and Open WebUI).
    - **For AI Agents (GitHub Copilot / Cline)**: Shared platform specification defining infrastructure topology, service endpoints, knowledge design, Qdrant MCP (`atlas_of_insight`) memory classification rules, and the automated workflow connecting **Evidence → Design (ADR / Principles) → Implementation** (*refer to `@docs/index.md` for each project's specific vision and requirements*).
    - **Language Policy**: While this template repository is maintained in English for broad distribution, **end users and teams are encouraged to write project documents, prompts, memory entries, and agent conversations in whichever language is most natural and productive for them.**

### Workspace Root & Path References

The Atlas repository root is the directory containing `README.md`, `docs/`, `src/`, and `tests/`. It may be the opened workspace itself, `atlas/`, or `code/atlas/`, depending on the development environment. Paths in this document are repository-root-relative unless an explicit container path is shown. The included Dev Container configuration mounts the repository at `/home/vscode/dev/code/atlas`.

---

## 1. Concept & Philosophy: Separating Knowledge Layers and AI Roles

### 1.1 Knowledge Evolution Cycle (Core Philosophy of Atlas of Insight)
In effective software engineering and research, knowledge should never remain trapped in isolated scratchpads or undocumented code. **Atlas of Insight** builds a living, durable knowledge system through the following loop:

```text
Question / Observation
    ↓
Experiment / Notebook (Kotlin / Python Notebooks)
    ↓
Evidence (Measurements & Empirical Data)
    ↓
Insight (Patterns & Validated Findings)
    ↓
Decision / ADR (Architecture Decision Records with Context & Rationale)
    ↓
Principle / Pattern (Design Principles, Patterns & Non-Functional Requirements)
    ↓
Working Code & Reusable Knowledge

```

### 1.2 Separating "Breadth" and "Depth" for Humans and AI Alike

In software development, attempting to handle **breadth (system-wide scope)** and **depth (granular implementation details)** simultaneously often leads to architectural drift and overlooked non-functional requirements (error handling, security, observability, performance).

This mirrors human engineering teams, where architects maintain the big picture while engineers dive deep into individual features—aligning through shared artifacts such as ADRs and design principles. AI agents face the same limitation: asking a single agent to go from raw concept to full implementation in one pass degrades quality due to context saturation and divided attention.

This platform systematizes the knowledge loop by pairing **two complementary AI agents** with **Qdrant MCP (Shared Memory)** across the Atlas of Insight layers:

1. **GitHub Copilot (Breadth, Exploration & Architecture / Chief Architect)**:
* **Owned Layers**: `docs/index.md` (project vision), `docs/notebooks/` (experiments & evidence extraction), `docs/adr/` (architectural decisions), and `docs/principles/` / `docs/patterns/` / `docs/glossary/` (principles, non-functional requirements, ubiquitous language).
* Focuses on hypothesis validation, system framing, and establishing quality baselines.


2. **Cline (Depth, Detailed Design & Implementation / Tech Lead & Engineer)**:
* **Owned Layers**: `docs/details/` (feature-level detailed designs), `src/` (application source code), and `tests/` (automated test suites).
* Scopes down to one feature at a time, retrieves the relevant principles, ADRs, and non-functional requirements from Qdrant MCP, and executes detailed design (**Plan**) followed by implementation and verification (**Act**).


3. **Qdrant MCP (`atlas_of_insight` / Shared Memory)**:
* Connects both agents to a **FastMCP** server backed by **Qdrant**, persisting experimental evidence, ADRs, principles, and detailed designs as semantically searchable shared memory.



### 1.3 System Architecture Overview

```mermaid
flowchart TB
    subgraph Host["Host OS (Direct GPU / Apple Silicon Metal Acceleration)"]
        Ollama["Ollama (:11434)<br/>Embedding: bge-m3 (1024-dim)<br/>LLM: qwen2.5:7b / qwen2.5-coder"]
    end

    subgraph Docker["Docker Compose Network"]
        subgraph Dev["dev Container (VS Code Dev Container / Python & Kotlin)"]
            Copilot["GitHub Copilot (Agent)<br/>Concept → Jupyter PoC → ADRs, Principles & NFRs"]
            Notebooks["Jupyter / Kotlin Notebooks (docs/notebooks/)<br/>Hypothesis Testing, Algorithm Benchmarks & RAG Eval"]
            Cline["Cline (Plan / Act)<br/>Feature Detailed Design → Implementation & pytest"]
            MkDocs["MkDocs Material (:8088)<br/>Live Docs Site & Batch PDF Publishing"]
            Copilot <--> Notebooks
        end

        MCP["mcp-qdrant (:8000)<br/>FastMCP (SSE Transport)<br/>qdrant_store / qdrant_find"]
        Qdrant[("qdrant (:6333)<br/>Collection: atlas_of_insight<br/>Shared Design Memory & Knowledge DB")]
        WebUI["open-webui (:3080)<br/>Knowledge Exploration & RAG Verification UI"]
    end

    Copilot -- "MCP over SSE<br/>http://mcp-qdrant:8000/sse" --> MCP
    Cline -- "MCP over SSE<br/>http://mcp-qdrant:8000/sse" --> MCP
    MCP -- "http://qdrant:6333" --> Qdrant
    WebUI -- "http://qdrant:6333" --> Qdrant

    MCP -. "[http://host.docker.internal:11434](http://host.docker.internal:11434)" .-> Ollama
    WebUI -. "[http://host.docker.internal:11434](http://host.docker.internal:11434)" .-> Ollama
    Dev -. "[http://host.docker.internal:11434](http://host.docker.internal:11434)" .-> Ollama

```

---

## 2. Repository Structure & Knowledge Layer Design

### 2.1 Directory Layout & Naming Convention

To avoid cross-platform path issues, all filenames and directories under managed folders use **lowercase snake_case (`_`)**. Documentation, executable notebooks, and domain knowledge sources live under `docs/` (built with MkDocs Material); shared operational guides live in the repository-root `operations/` directory, cleanly separated from agent configurations and application source code.

```text
atlas-of-insight/
├── .devcontainer/
│   └── devcontainer.json               # VS Code Dev Container configuration
│   └── dev/rules/
│       ├── copilot-instructions.md     # Copilot instructions (Vision, PoC, ADRs, Principles, NFRs)
│       └── .clinerules                 # Cline instructions (Plan: Detailed Design / Act: Code & Tests)
├── operations/                         # Shared platform, AI workflow & setup guides
│   ├── ai_development_pipeline.md     # This document (Platform specification & workflow guide)
│   └── setup_checklist.md             # Environment setup & health-check runbook
├── dev/
│   ├── Dockerfile                      # Python + OpenJDK 17 + Kotlin LSP + PDF export dependencies
│   ├── requirements_dev.txt            # Jupyter / Qdrant / Ollama / MkDocs packages
│   └── .vscode/
│       ├── settings.json
│       ├── extensions.json
│       └── mcp.json                    # Copilot MCP connection config (SSE)
├── mcp-qdrant/
│   └── server.py                       # FastMCP + Host Ollama Qdrant MCP server
├── docs/                               # [Knowledge Assets: CC BY-SA 4.0] MkDocs root
│   ├── index.md                        # Project-specific vision & goals (filled by template users)
│   ├── principles/                     # Long-lived design philosophies, NFRs & conventions
│   │   ├── design_principles.md
│   │   ├── architecture_principles.md
│   │   └── non_functional_requirements.md
│   ├── patterns/                       # Validated, reusable design patterns
│   │   ├── responsibility_driven_design.md
│   │   └── state_machine_pattern.md
│   ├── glossary/                       # Ubiquitous language & shared terminology
│   │   ├── vocabulary.md
│   │   └── ubiquitous_language.md
│   ├── adr/                            # Architecture Decision Records (Decisions & Rationale)
│   │   ├── adr_0001_local_first_ai.md
│   │   └── adr_0002_qdrant_mcp_memory.md
│   ├── details/                        # Feature-level detailed designs generated by Cline
│   ├── notebooks/                      # [Evidence Layer] Python / Kotlin verification notebooks
│   │   └── poc_feasibility.ipynb
│   └── knowledge/                      # Domain knowledge sources for RAG ingestion (excluded from nav)
│       ├── policies/                   # Rules & policies (time-versioned / lifecycle managed)
│       └── catalog/                    # Domain items / reference records (fuzzy top-K retrieval)
├── src/                                # [Code Assets: Apache 2.0] Application source code
├── tests/                              # [Code Assets: Apache 2.0] Automated test suite (pytest)
├── scripts/                            # Operational & ingestion automation scripts
├── docker-compose.yml                  # Service orchestration (dev, qdrant, open-webui, mcp-qdrant)
├── mkdocs.yml                          # MkDocs Material site & PDF publishing configuration
├── LICENSE                             # Apache License 2.0 (Code & infrastructure assets)
├── LICENSE-docs                        # CC BY-SA 4.0 (Documentation & knowledge assets)
├── NOTICE                              # Attribution & copyright notices
└── README.md                           # Repository entry point

```

### 2.2 Inter-Service Endpoint Specification (Agent Reference)

When services or agent-generated code inside `dev`, `mcp-qdrant`, or `open-webui` communicate across containers, use the following endpoints:

| Service | Role | Container-to-Container URL | Host Port | Notes |
| --- | --- | --- | --- | --- |
| **Ollama** | Inference LLM / Embeddings | `http://host.docker.internal:11434` | `11434` | Runs natively on the host OS |
| **Qdrant** | Vector Database | `http://qdrant:6333` | `6333` | Web UI: `http://localhost:6333/dashboard` |
| **mcp-qdrant** | MCP Server (SSE) | `http://mcp-qdrant:8000/sse` | `8000` | Shared memory collection: `atlas_of_insight` |
| **open-webui** | RAG Verification Chat UI | `http://open-webui:8080` | `3080` | Browser: `http://localhost:3080` |
| **MkDocs** | Documentation Preview | `http://localhost:8088` | `8088` | When running `mkdocs serve` inside `dev` |

### 2.3 Domain Knowledge Ingestion Patterns (`docs/knowledge/`)

Application-level RAG knowledge sources are organized into two ingestion pipelines depending on retrieval semantics (using deterministic `uuid5` point IDs to guarantee idempotent re-ingestion):

1. **Policies & Rules (`docs/knowledge/policies/`): Time-Versioned / Lifecycle Filtering**
* Rules and policies evolve or expire over time; manage effective periods via Markdown YAML frontmatter.
* **Payload**: `doc_type: "policy"`, `doc_id`, `version`, `effective_from` (UNIX timestamp), `effective_to` (UNIX timestamp), `status` (`"active"` / `"superseded"` / `"repealed"`).
* **Retrieval Rule**: Filter by `status == "active"` for current queries, or `effective_from <= target_date <= effective_to` for point-in-time historical queries.


2. **Catalog & Reference Items (`docs/knowledge/catalog/`): Fuzzy Top-K Ranking**
* Designed for human-in-the-loop selection from ranked candidates; embed **1 record = 1 Qdrant point** formatted as natural descriptive text covering name, category, attributes, and use cases.
* **Payload**: `doc_type: "catalog_item"`, `item_id`, `name`, `text`, `status` (`"active"` / `"discontinued"`).
* **Retrieval Rule**: Run vector similarity search via `query_points()` and return Top-K ranked candidates (e.g., top 5–10) ordered by score.



---

## 3. Environment Setup & Configuration

### 3.1 Host OS: Prepare Ollama Models

Install [Ollama](https://ollama.com) on the host machine and pull the required embedding and chat/coding models:

```bash
ollama pull bge-m3              # Multilingual embedding model (1024 dimensions)
```

Select the inference models according to the GPU and available memory:

* **No usable GPU / CPU-only host**: Start with `qwen2.5:7b` for general reasoning
  and tool calling. Omit `qwen2.5-coder:14b` unless benchmarked performance and
  memory capacity justify it.
* **Discrete GPU or Apple Silicon**: `qwen2.5:7b` is the conservative baseline.
  Use `qwen2.5-coder:14b` when VRAM or unified memory is sufficient.
* **Intel integrated GPU (for example, Iris)**: Use `gemma4:12b` for architecture
  and Plan mode. If memory pressure or latency is unacceptable, compare
  `gemma4:e4b`. Use `qwen3.5:9b` for Act mode and Notebook-assisted code changes.
  Benchmark actual notebook execution independently of model-generated answers.

Pull optional candidates only as needed:

```bash
ollama pull qwen2.5:7b
ollama pull qwen2.5-coder:14b
ollama pull gemma4:12b
ollama pull gemma4:e4b
ollama pull qwen3.5:9b
```

### 3.2 `docker-compose.yml`

```yaml
services:
  dev:
    image: "dev:python3"
    build:
      context: "."
      dockerfile: ./dev/Dockerfile
      args:
        VARIANT: "3"
    ports:
      - "8088:8088"   # MkDocs live preview
    volumes:
      - ..:/home/vscode/dev/atlas:cached
      - ./dev/.vscode:/home/vscode/dev/.vscode:cached
    extra_hosts:
      - "host.docker.internal:host-gateway"
    tty: true
    command: bash

  qdrant:
    image: qdrant/qdrant
    container_name: qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant:/qdrant/storage

  open-webui:
    image: ghcr.io/open-webui/open-webui:main
    container_name: open-webui
    ports:
      - "3080:8080"
    environment:
      - OLLAMA_BASE_URL=[http://host.docker.internal:11434](http://host.docker.internal:11434)
      - WEBUI_AUTH=false
      - VECTOR_DB=qdrant
      - QDRANT_URI=http://qdrant:6333
      - RAG_EMBEDDING_ENGINE=ollama
      - RAG_EMBEDDING_MODEL=bge-m3
      - RAG_OLLAMA_BASE_URL=[http://host.docker.internal:11434](http://host.docker.internal:11434)
    extra_hosts:
      - "host.docker.internal:host-gateway"
    depends_on:
      qdrant:
        condition: service_started

  mcp-qdrant:
    image: python:3.12-slim
    container_name: mcp-qdrant
    working_dir: /app
    volumes:
      - ./mcp-qdrant:/app
    command: >
      sh -c "pip install --no-cache-dir fastmcp qdrant-client httpx &&
             python server.py"
    ports:
      - "8000:8000"
    environment:
      - QDRANT_URL=http://qdrant:6333
      - COLLECTION_NAME=atlas_of_insight
      - OLLAMA_URL=[http://host.docker.internal:11434](http://host.docker.internal:11434)
      - EMBEDDING_MODEL=bge-m3
    extra_hosts:
      - "host.docker.internal:host-gateway"
    depends_on:
      qdrant:
        condition: service_started

volumes:
  qdrant:

```

### 3.3 `dev/Dockerfile` & `dev/requirements_dev.txt`

The Dev Container image installs OpenJDK 17 (for Kotlin Notebooks) alongside WeasyPrint and CJK fonts for PDF generation, while `dev/requirements_dev.txt` provisions Jupyter, Qdrant clients, Ollama SDKs, and MkDocs plugins *(see `dev/Dockerfile` and `dev/requirements_dev.txt` in the repository for full definitions)*.

### 3.4 `mcp-qdrant/server.py` (FastMCP + Host Ollama Integration)

A lightweight FastMCP server bridging Qdrant and the host Ollama (`bge-m3`) instance, exposing `qdrant_store` (embed and persist knowledge entries) and `qdrant_find` (semantic retrieval) *(see `mcp-qdrant/server.py` for the full server implementation)*.

### 3.5 `mkdocs.yml` (Static Site, Notebook Rendering & Batch PDF Export)

Configures MkDocs Material with `mkdocs-jupyter` and `with-pdf` plugins so Markdown docs and executable notebooks render together as both a live web portal and a single distributable PDF *(see `mkdocs.yml` for the complete configuration)*.

### 3.6 VS Code (Dev Container) MCP Configuration

Configures GitHub Copilot (`dev/.vscode/mcp.json`) and Cline (`cline_mcp_settings.json`) to connect to `mcp-qdrant` over SSE at `http://mcp-qdrant:8000/sse`.

**Cline MCP settings (`cline_mcp_settings.json`)**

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

---

## 4. Agent Collaboration Protocol (Memory Tags & Instruction Files)

### 4.1 Shared Memory Classification Tags (`atlas_of_insight`)

To keep Qdrant entries structured across knowledge layers, prefix every entry stored via `qdrant_store` with one of the following classification tags (the body content itself may be written in the user's preferred working language):

* `[Evidence: <Experiment Topic>]` — Empirical measurements and notebook findings stored by Copilot
* `[ADR: <Decision Title>]` — Architecture Decision Records stored by Copilot
* `[Principles: <Principle / NFR Topic>]` — Design principles, boundaries, and non-functional requirements
* `[Glossary: <Term>]` — Ubiquitous language definitions
* `[Detailed Design: <Feature Name>]` — Feature-level design specs generated in Cline Plan mode
* `[Implemented: <Feature Name>]` — Completed implementation and test verification records stored in Cline Act mode

### 4.2 Copilot Instructions: `.devcontainer/dev/rules/copilot-instructions.md`

Defines Copilot's role as **Chief Architect**, governing Jupyter PoC execution, ADR and principle authoring, and atomic topic-by-topic persistence into Qdrant MCP. The Dev Container mounts this source file as the active Copilot instructions.

### 4.3 Cline Instructions: `.devcontainer/dev/rules/.clinerules`

Defines Cline's role as **Tech Lead & Implementation Engineer**, governing feature-level detailed design in **Plan** mode and implementation, `pytest` verification, and completion logging in **Act** mode. The Dev Container mounts this source file as the active Cline rules.

---

## 5. End-to-End Workflow & Documentation Publishing

* **Phase 0 (`Observation → Experiment → Evidence`)**: Use Copilot + Jupyter (`docs/notebooks/`) to validate feasibility and persist findings under `[Evidence: ...]`.
* **Phase 1 (`Insight → ADR → Principles`)**: Synthesize evidence into ADRs (`docs/adr/`) and principles/NFRs (`docs/principles/`), storing each topic atomically in Qdrant.
* **Phase 2 (`Feature-Level Detailed Design`)**: Switch to Cline (**Plan** mode) to generate feature specs in `docs/details/` grounded in stored ADRs and principles.
* **Phase 3 (`Autonomous Implementation & Verification`)**: Switch to Cline (**Act** mode) to implement code in `src/`, run `pytest` in `tests/`, resolve failures, and log completion under `[Implemented: ...]`.
* **Phase 4 (`Publishing & Sharing Knowledge`)**: Preview the knowledge base via `mkdocs serve` or export a complete PDF bundle via `ENABLE_PDF_EXPORT=1 mkdocs build` *(see `operations/setup_checklist.md` for step-by-step verification commands)*.

---

## 6. Licensing & Maintenance

* **Code & Infrastructure Assets (`Apache License 2.0`)**: `src/`, `tests/`, `scripts/`, `mcp-qdrant/`, `dev/`, `docker-compose.yml`, and related configuration files are licensed under the Apache License 2.0.
* **Knowledge Assets (`CC BY-SA 4.0`)**: Documentation, ADRs, principles, patterns, glossaries, notebooks, and knowledge artifacts under `docs/` (and `README.md`) are licensed under Creative Commons Attribution-ShareAlike 4.0 International.

Developed and maintained by **jp-rad**.
