# ADR 0001: Human Review for External Responses (Illustrative Example)

> **Status:** Example only — not an approved decision for a real project.  
> **Scope:** Inquiry-handling assistant example.

## Context

An inquiry assistant might produce response drafts based on retrieved support material. Sending an incorrect or unsupported response could mislead a customer. The actual workflow, risk tolerance, and applicable policies have not been established in this template.

## Evidence

No experiment or user research in this repository validates this decision. The risk described above is a motivating consideration, not empirical evidence.

## Decision

For this example only, assume that a human reviews a response draft before it is sent externally. Do not treat this example as a project requirement without stakeholder review.

## Alternatives

- Permit automatic sending for a narrowly defined, verified class of inquiries.
- Provide source retrieval without generating a response draft.
- Use a draft-only workflow with different review requirements by risk category.

## Consequences

- Human review may reduce the chance of unsupported external claims but adds workflow effort.
- The appropriate review boundary requires user research, policy analysis, and measured evaluation.
- Any real decision should define accountability, exceptions, and evidence for its acceptance criteria.
