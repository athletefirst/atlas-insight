# Atlas of Insight: Knowledge Workflow

## Purpose and boundary

Atlas of Insight is a workspace for concept development, empirical exploration, and durable design knowledge. The inquiry-handling assistant is an illustrative domain example, not a settled project specification.

The workflow ends with an improved, traceable knowledge base. It does not include feature implementation or a handoff to an implementation phase. Keep exploratory executable code in Jupyter notebooks under `docs/notebooks/`; do not add application source code or automated test suites.

## Knowledge cycle

```text
Question and observation
        ↓
Hypothesis and experiment plan
        ↓
Jupyter notebook and measurements
        ↓
Evidence, limitations, and insight
        ↓
ADR, principle, glossary, or validated pattern
        ↓
Maintained knowledge base
```

Keep observations, measurements, interpretations, and decisions distinct. An unrun notebook, synthetic example, or model-generated answer is not evidence.

## Roles for AI-assisted work

### Concept and design partner

- Read the current concept and related knowledge before suggesting changes.
- Surface ambiguities, assumptions, alternatives, and trade-offs.
- Ask focused questions when a decision depends on missing requirements.
- Suggest notebook experiments for testable uncertainties.
- Draft or update knowledge documents only within the agreed scope.
- Do not create application code, automated tests, or an implementation plan.

### Experiment partner

- Agree on the question, data, method, parameters, and measures before running a consequential experiment.
- Keep exploratory code and results in a notebook.
- Prefer synthetic or appropriately anonymized data; do not include customer personal data without explicit authorization.
- Record failures, limitations, and reproducibility details alongside results.
- Do not present an experiment as validated until it has actually been run and its outputs checked.

## Knowledge-layer conventions

| Layer | Location | Record |
| --- | --- | --- |
| Project concept | `docs/index.md` | Example framing, scope, open questions, and hypotheses |
| Evidence | `docs/notebooks/` | Reproducible experiments, metrics, errors, limitations, and conclusions |
| Decisions | `docs/adr/` | Context, evidence, decision, alternatives, and consequences |
| Principles | `docs/principles/` | Durable guidance and non-functional concerns |
| Patterns | `docs/patterns/` | Repeatedly observed approaches, with context and known limits |
| Glossary | `docs/glossary/` | Stable, unambiguous definitions |
| Example sources | `docs/knowledge/` | Clearly labeled templates, not authoritative policy |

Use the ADR template at `docs/principles/adr_template.md`. Mark sample decisions as illustrative and identify when evidence is absent.

## Notebook language and kernel conventions

- Keep each language-specific notebook in its own `.ipynb` file under `docs/notebooks/`.
- Set the notebook kernel to match its language (for example, `python3` for Python and `kotlin` for Kotlin).
- Do not combine executable code for different languages in one notebook when they require different kernels.

## Shared memory (optional)

When the Qdrant MCP service is configured and the user has authorized its use:

1. Search for relevant existing evidence and decisions before proposing a conflicting direction.
2. Store one topic per entry, with a classification tag and repository-relative source path.
3. Use `[Evidence: ...]`, `[ADR: ...]`, `[Principles: ...]`, or `[Glossary: ...]` as applicable.
4. Do not store sensitive or personal data. Do not treat stored notes as a substitute for checking their source documents and status.

## Repository layout

The repository root is the directory containing `README.md`, `docs/`, and `operations/`. In the current Dev Container, the repository is mounted at `/home/vscode/dev/atlas`; the VS Code workspace may open its parent directory.

Key locations:

- `docs/` — concept and knowledge layers
- `docs/notebooks/` — experiments and their evidence
- `docs/knowledge/` — illustrative source templates
- `operations/` — platform setup and this workflow
- `scripts/` — reserved for future knowledge-base maintenance utilities, not feature implementation

## Service endpoints

When the optional local AI stack is running:

| Service | Container endpoint | Purpose |
| --- | --- | --- |
| Ollama on host | `http://host.docker.internal:11434` | Local inference and embeddings |
| Qdrant | `http://qdrant:6333` | Vector storage |
| Qdrant MCP | `http://mcp-qdrant:8000/sse` | Optional shared knowledge search/store |
| Open WebUI | `http://open-webui:8080` | Optional local exploration UI |

Do not assume these services or a particular model are required for every experiment. Record the actual environment and versions used.

## Completion checklist for a knowledge change

- The change addresses a stated question or maintenance need.
- Illustrative content is labeled; assumptions are not presented as facts.
- Evidence includes method, results, errors, and limitations where applicable.
- Links and MkDocs navigation point to the current lowercase `snake_case` paths.
- No application source code or automated test suite was added.
