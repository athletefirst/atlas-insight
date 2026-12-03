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

When the `qdrant-mcp-server` is available and this workflow is authorized, use its tools based on the request's intent; users do not need to name a tool on every turn.

1. Use `search_notes` before relying on prior decisions, known issues, or shared knowledge that could affect the current work. Search results are discovery aids, not authoritative sources; check the referenced document and confirm its current status.
2. Use `store_note` for finalized decisions, validated findings, or confirmed root causes and resolutions, or when the user explicitly asks to remember something. Do not store drafts, hypotheses, unrun experiment results, routine conversation, or illustrative examples as facts.
3. Keep each note atomic and include a classification such as `[Evidence: ...]`, `[ADR: ...]`, `[Principles: ...]`, or `[Glossary: ...]`, plus its repository-relative source path.
4. Never store personal, confidential, or credential data. Ask first when authorization or sensitivity is unclear.
5. Natural-language intent can guide tool selection, but does not guarantee that a tool is available, approved, or successfully called. Report completion only after a successful tool result.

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
| Qdrant MCP | `http://mcp-qdrant:8000/mcp` | Optional shared knowledge search/store |
| Open WebUI | `http://open-webui:8080` | Optional local exploration UI |

Do not assume these services or a particular model are required for every experiment. Record the actual environment and versions used.

## Completion checklist for a knowledge change

- The change addresses a stated question or maintenance need.
- Illustrative content is labeled; assumptions are not presented as facts.
- Evidence includes method, results, errors, and limitations where applicable.
- Links and MkDocs navigation point to the current lowercase `snake_case` paths.
- No application source code or automated test suite was added.
