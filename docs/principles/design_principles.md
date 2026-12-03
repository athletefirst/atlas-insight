# Design Principles

These principles guide the creation of a useful, trustworthy knowledge base. The inquiry-assistant examples are illustrative and do not establish requirements for a real deployment.

## Separate observations, evidence, interpretation, and decisions

Label what was observed, what was measured, what is inferred, and what has been decided. Preserve uncertainty and limitations.

## Investigate before committing

Use focused, reproducible notebook experiments to examine consequential technical assumptions. Define the question and evaluation method before interpreting results.

## Keep sources traceable

Record source identity, ownership, revision, and applicability where available. Make it possible for a reader to understand the basis and limits of a finding.

## Minimize sensitive data

Prefer synthetic or appropriately anonymized data for experiments. Do not add customer personal data or confidential source material without explicit authorization and an approved handling process.

## Keep human accountability explicit

For the example inquiry assistant, treat generated material as a proposal for human assessment, not as authoritative guidance or an external action.

## Prefer durable, reusable knowledge

Keep project-specific vision in `docs/index.md`, empirical evidence in notebooks, decisions in ADRs, durable guidance in principles, and validated recurring approaches in patterns.
