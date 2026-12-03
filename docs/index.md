# Atlas of Insight: Project Concept

## Purpose of this document

This file is the project-specific concept brief for an Atlas of Insight knowledge base. The inquiry-handling assistant described below is an **illustrative example**, not a confirmed product requirement or a record of validated evidence. Replace or adapt it when using this template.

The workspace is for concept framing, empirical exploration in Jupyter, and design knowledge. It does not include an application implementation phase. Keep experimental code in `docs/notebooks/`; do not create application source or automated test suites here.

## Example problem space

### Observation to validate

Support staff may need to consult policy documents, product guidance, and prior cases while handling customer inquiries. It is not yet established that a knowledge assistant would improve the speed, consistency, or quality of this work.

### Example users and scenarios

- **Potential users:** customer-support agents, policy owners, and support operations leads.
- **Potential scenarios:** locating applicable guidance, reviewing similar cases, preparing a response draft, and identifying cases that need specialist attention.

These are prompts for discovery. Confirm the actual users, workflow, and pain points before treating them as project requirements.

## Goals and non-goals

### Goals for the knowledge work

- Clarify the problem, users, constraints, and non-goals.
- Identify assumptions that can be investigated with small, reproducible notebook experiments.
- Record observations separately from measured evidence, interpretations, and decisions.
- Maintain traceable ADRs, principles, patterns, and domain terminology.

### Example solution goals to investigate

- Find relevant, currently applicable support guidance.
- Make the source and uncertainty of retrieved information visible.
- Explore whether response drafts can be grounded in approved sources.
- Identify cases where a human specialist should review or take over.

### Workspace non-goals

- Building or maintaining a deployable application.
- Creating application source directories or automated test suites.
- Treating model output, synthetic data, or an unrun notebook as validated evidence.
- Assuming that a particular model, database, retrieval method, or threshold has been selected.

## Questions and assumptions

Use this section to track open questions. Add an owner or review date when useful.

| Topic | Question or assumption | Status |
| --- | --- | --- |
| Users | Who handles the inquiries, and who owns the source policies? | Open |
| Sources | Which documents are authoritative, and how are revisions published? | Open |
| Privacy | What customer or organizational data may be used in experiments? | Open |
| Workflow | Is the intended output search guidance, a draft, triage, or some combination? | Open |
| Oversight | Which actions or cases require human review? | Open |
| Evaluation | What baseline and evidence would demonstrate useful improvement? | Open |

## Hypotheses for notebook experiments

These are candidate questions, not established findings:

1. A small curated set of representative inquiries and policies may be sufficient to compare candidate retrieval approaches.
2. Showing source excerpts and document dates may help reviewers identify irrelevant or stale results.
3. Ambiguous or unsupported inquiries may need an explicit escalation or abstention path.

For each experiment, record its data source, setup, parameters, metrics, error cases, limitations, and conclusion in a notebook under `docs/notebooks/`. Do not include real customer personal data; use synthetic or appropriately anonymized examples.

## Candidate success measures

Set targets only after defining the users, baseline, evaluation set, and consequences of errors.

| Measure | Example evaluation question | Target |
| --- | --- | --- |
| Retrieval relevance | Are useful sources present in the top results? | To be defined |
| Source currency | Are outdated or superseded documents surfaced? | To be defined |
| Grounding | Can reviewers trace draft claims to supplied sources? | To be defined |
| Escalation | Are uncertain or policy-sensitive cases surfaced for review? | To be defined |
| Usability | Can intended users find and assess information in their workflow? | To be defined |

## Knowledge layers

- **Evidence:** notebook experiments with methods, results, limitations, and conclusions.
- **ADRs:** contextualized decisions with evidence, alternatives, and consequences. Mark illustrative examples clearly.
- **Principles:** durable guidance that is independent of a single experiment.
- **Patterns:** approaches that have been observed to work repeatedly; do not promote an unvalidated idea as a proven pattern.
- **Glossary:** shared definitions for terms used in the example domain.
- **Knowledge sources:** sample document templates only; they are not real support policies.

## Related documents

- [Design principles](principles/design_principles.md)
- [Naming convention](principles/naming_convention.md)
- [Glossary](glossary/inquiry_assistant_terms.md)
- [Knowledge source templates](knowledge/readme.md)

Platform guidance is maintained separately in `operations/setup_checklist.md` and `operations/ai_development_pipeline.md`.
