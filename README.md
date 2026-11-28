# Atlas of Insight

![Code License](https://img.shields.io/badge/code-Apache%202.0-blue)
![Knowledge License](https://img.shields.io/badge/knowledge-CC%20BY--SA%204.0-green)
![Docs](https://img.shields.io/badge/docs-MkDocs-blue)
![Notebook](https://img.shields.io/badge/notebook-Kotlin-orange)
![ADR](https://img.shields.io/badge/ADR-Decision%20Records-purple)

*From evidence to insight, from insight to principles.*

## Where observations become insights, insights become decisions, and decisions become principles.

Atlas of Insight is a living atlas of observations, experiments, architectural decisions, domain knowledge, and evolving design principles.

It combines executable notebooks, Architecture Decision Records (ADRs), documentation, and local LLM-powered knowledge tools into a unified knowledge system.

Rather than treating AI as a source of truth, Atlas of Insight uses local LLMs as collaborative tools for exploration, organization, validation, and continuous refinement of knowledge grounded in evidence and experience.

---

# Vision

Knowledge should not remain as isolated observations, temporary notes, or forgotten decisions.

Atlas of Insight exists to transform:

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

into a durable and reusable knowledge system.

---

# Philosophy

## Evidence Before Opinion

Insights should emerge from observations, measurements, experiments, and accumulated experience whenever possible.

## Insight Before Rules

Rules, conventions, and design patterns should evolve from validated insights rather than assumptions.

## Decisions Deserve Context

Architectural decisions are valuable only when their rationale, alternatives, evidence, and consequences are preserved.

## Knowledge Evolves

Principles are not immutable truths.

They grow through experimentation, reflection, feedback, and accumulated experience.

## Human + AI Collaboration

Atlas of Insight is designed for both human understanding and AI-assisted knowledge discovery.

Knowledge should be:

- Discoverable
- Traceable
- Explainable
- Reproducible
- Reusable

---

# Local AI Ecosystem

Atlas of Insight integrates with a local-first AI environment.

## AI Components

- Ollama
- Open WebUI
- Qdrant
- Continue
- Kotlin Notebook
- MkDocs Material

## Purpose

The local AI ecosystem enables:

- Knowledge exploration
- Knowledge retrieval (RAG)
- Architecture review
- Documentation discovery
- ADR analysis
- Principle refinement
- Experiment review

while keeping all knowledge and reasoning under local control.

---

# Repository Structure

```text
atlas-of-insight/

├ .devcontainer/
│   └ devcontainer.json
│
├ .vscode/
│   ├ settings.json
│   ├ tasks.json
│   ├ launch.json
│   └ extensions.json
│
├ docs/
│   ├ index.md
│   │
│   ├ principles/
│   │   ├ DesignPrinciples.md
│   │   ├ NamingConvention.md
│   │   └ ArchitecturePrinciples.md
│   │
│   ├ patterns/
│   │   ├ ResponsibilityDrivenDesign.md
│   │   └ StateMachinePattern.md
│   │
│   ├ glossary/
│   │   ├ Vocabulary.md
│   │   └ UbiquitousLanguage.md
│   │
│   ├ adr/
│   │   ├ ADR-0001-use-exiting.md
│   │   ├ ADR-0002-domain-first.md
│   │   └ ADR-0003-example.md
│   │
│   └ notebooks/
│       ├ IdleDetection.ipynb
│       ├ SensorAnalysis.ipynb
│       ├ StrokeDetection.ipynb
│       └ StateMachineExperiment.ipynb
│
├ scripts/
│
├ docker-compose.yml
├ mkdocs.yml
├ requirements.txt
│
├ README.md
├ NOTICE
├ LICENSE
└ LICENSE-docs
```

---

# Knowledge Layers

## Principles

Long-lived design philosophies and architectural beliefs.

Examples:

- Domain First
- Responsibility First
- Explicit Boundaries
- Evidence Driven Design

---

## ADRs

Architecture Decision Records preserve important decisions and the reasoning behind them.

Each ADR should include:

- Context
- Evidence
- Decision
- Alternatives
- Consequences

---

## Patterns

Reusable approaches that emerge from successful implementations and repeated observations.

Examples:

- State Machine Modeling
- Responsibility Driven Design
- Domain Modeling Patterns

---

## Glossary

A shared and evolving vocabulary.

The glossary establishes a common language for humans and AI systems.

---

## Notebooks

Executable knowledge artifacts.

Examples:

- Sensor analysis
- Threshold calibration
- Statistical evaluation
- State machine validation
- Algorithm comparison
- Experimental studies

Notebooks serve as the evidence layer of the repository.

---

# Intended Workflow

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

# Technology Stack

## Development

- VS Code
- Git
- Continue
- Jupyter Extension
- Markdown

## Documentation

- MkDocs Material

## Experimentation

- Kotlin Notebook
- Jupyter

## AI

- Ollama
- Open WebUI
- Qdrant

---

# Licensing

Atlas of Insight adoptsense 2.0.

Examples:

- Source code
- Scripts
- Templates
- Docker assets
- Automation
- Dev Containers
- VS Code configurations

See:

- LICENSE
- https://www.apache.org/licenses/LICENSE-2.0

---

## Knowledge Assets

Licensed under Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0).

Examples:

- README.md
- Documentation
- ADRs
- Design Principles
- Patterns
- Glossaries
- Notebooks
- Research Notes
- Knowledge Artifacts

See:

- LICENSE-docs
- https://creativecommons.org/licenses/by-sa/4.0/
- https://creativecommons.org/licenses/by-sa/4.0/legalcode

---

# Maintainer

Developed and maintained by **jp-rad**.

---

# Atlas of Insight

*From evidence to insight, from insight to principles.*

**Where observations become insights, insights become decisions, and decisions become principles.**