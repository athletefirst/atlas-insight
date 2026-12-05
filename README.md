# Atlas of Insight

Atlas of Insight is a knowledge-base template for shaping concepts, recording evidence, and documenting design decisions. It is not an application implementation workspace.

The example used in this repository is an **inquiry-handling assistant**. It is illustrative: its users, requirements, policies, architecture, and success criteria are prompts for discussion, not approved facts or decisions.

## What belongs here

- Project vision, scope, assumptions, and open questions in `docs/index.md`
- Small, reproducible experiments in Jupyter notebooks under `docs/notebooks/`
- Evidence, decisions, principles, patterns, and shared terminology under `docs/`
- Reusable policy and catalog document templates under `docs/knowledge/`
- Platform setup and knowledge-workflow guidance under `operations/`

Application source code and automated test suites are outside this workspace's scope. Experimental code belongs in notebooks and must be accompanied by its question, method, results, limitations, and conclusion. Do not treat generated or unverified output as evidence.

## Knowledge workflow

```text
Concept and open questions
        ↓
Hypotheses and notebook experiments
        ↓
Evidence, limitations, and insights
        ↓
ADRs, principles, patterns, and glossary
        ↓
Maintained knowledge base
```

This workflow ends with documented knowledge and design. It does not hand off to an implementation phase.

## Repository map

```text
atlas/
├── .devcontainer/
│   ├── dev/
│   │   ├── .vscode/
│   │   │   ├── mcp.json
│   │   │   ├── launch.json
│   │   │   └── settings.json
│   │   ├── rules/
│   │   │   ├── .clinerules
│   │   │   └── copilot-instructions.md
│   │   ├── Dockerfile
│   │   └── requirements_dev.txt
│   ├── mcp-qdrant/
│   │   ├── Dockerfile
│   │   └── app/
│   │       └── server.py
│   ├── cline_mcp_setup.md
│   ├── devcontainer.json
│   └── docker-compose.yml
├── docs/
│   ├── adr/
│   ├── glossary/
│   ├── knowledge/
│   │   ├── catalog/
│   │   └── policies/
│   ├── notebooks/
│   ├── patterns/
│   ├── principles/
│   └── index.md
├── operations/
├── scripts/
├── .vscode/
├── mkdocs.yml
├── requirements.txt
├── LICENSE
└── LICENSE-docs
```

See [operations/setup_checklist.md](operations/setup_checklist.md) for the setup sequence and the complete documentation-oriented tree.
The optional Compose stack runs Qdrant, Open WebUI, and the Qdrant MCP server; Ollama runs on the host when needed.

## Start here

1. Read `docs/index.md` and distinguish the example from decisions about your own project.
2. Record unanswered questions and assumptions before choosing a design.
3. Use `docs/notebooks/experiment_template.ipynb` to plan and record an experiment.
4. Update an ADR, principle, pattern, or glossary entry only when its status and evidence are clear.
5. Use `operations/ai_development_pipeline.md` for collaboration and knowledge-recording conventions.

## Publishing

The documentation is built and deployed to [GitHub Pages](https://athletefirst.github.io/atlas-insight/) when changes are pushed to `main`. Notebook cells run as part of the build. In the repository's **Settings → Pages**, set the build and deployment source to **GitHub Actions**. The workflow can also be started manually from the Actions tab.

## Licensing

- Platform and configuration assets are covered by [LICENSE](LICENSE).
- Documentation and knowledge assets are covered by [LICENSE-docs](LICENSE-docs).
