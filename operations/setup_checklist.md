# Setup Checklist

## Purpose

Prepare the Atlas of Insight knowledge workspace for concept development, Jupyter experiments, and documentation review. The inquiry-handling assistant is an example domain only.

This checklist does not set up an application development or testing workflow.

## 1. Locate the repository root

The repository root contains `README.md`, `docs/`, and `operations/`. Do not use `src/` or `tests/` as root markers; they are outside this workspace's scope.

In the current Dev Container, the repository is mounted at `/home/vscode/dev/atlas`. The VS Code workspace may open `/home/vscode/dev`, its parent.

## 2. Final documentation-oriented directory layout

The paths below are relative to the repository root. Files under `.devcontainer/` provide the optional local environment; the knowledge artifacts live under `docs/`.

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
│   │   ├── adr_0001_human_review_for_external_responses.md
│   │   └── adr_template.md
│   ├── glossary/
│   │   └── inquiry_assistant_terms.md
│   ├── knowledge/
│   │   ├── catalog/
│   │   │   └── catalog_item_template.md
│   │   ├── policies/
│   │   │   └── policy_template.md
│   │   └── readme.md
│   ├── notebooks/
│   │   └── experiment_template.ipynb
│   ├── patterns/
│   │   └── readme.md
│   ├── principles/
│   │   ├── design_principles.md
│   │   └── naming_convention.md
│   └── index.md
├── operations/
│   ├── ai_development_pipeline.md
│   └── setup_checklist.md
├── scripts/
│   └── readme.md
├── .vscode/
│   └── extensions.json
├── mkdocs.yml
├── requirements.txt
├── README.md
├── LICENSE
└── LICENSE-docs
```

Do not add application `src/` or automated `tests/` directories as part of this workspace.

## 3. Prepare the optional local environment

- Install Docker and the VS Code Dev Containers extension if using the included container setup.
- Install and start Ollama on the host only if an experiment requires local model inference or embeddings.
- Choose models based on the experiment's question and available resources; record exact model names and versions in the notebook.
- Open the repository in VS Code and use **Reopen in Container** when prompted.
- Keep local credentials and environment-specific settings out of tracked files.

The selected Dev Container configuration is `.devcontainer/devcontainer.json`, which uses `.devcontainer/docker-compose.yml`. Ollama is not included in Compose; when local model inference or embeddings are needed, run Ollama on the host.

### Enable Kotlin notebooks

The Dev Container installs the Kotlin Jupyter kernel and OpenJDK 17, with `JAVA_HOME` set to `/usr/lib/jvm/java-17-openjdk-amd64`. Rebuild the container in VS Code (**Dev Containers: Rebuild Container**) after changing its image or development requirements. The experiment template uses the Python kernel; for a Kotlin notebook, use **Select Kernel** and choose **Kotlin**.

To start the optional stack manually from the repository root:

```bash
docker compose -f .devcontainer/docker-compose.yml up -d --build
docker compose -f .devcontainer/docker-compose.yml ps
```

## 4. Check services only when needed

The optional stack provides Qdrant, Open WebUI, and the Qdrant MCP server. Ollama runs on the host.

| Service | Address from a container | Host address |
| --- | --- | --- |
| Ollama | `http://host.docker.internal:11434` | `http://localhost:11434` |
| Qdrant | `http://qdrant:6333` | `http://localhost:6333` |
| Qdrant dashboard | — | `http://localhost:6333/dashboard` |
| Open WebUI | `http://open-webui:8080` | `http://localhost:3080` |
| Qdrant MCP | `http://mcp-qdrant:8000/mcp` | `http://localhost:8000/mcp` |

The VS Code workspace MCP entry is maintained in `.devcontainer/dev/.vscode/mcp.json` and is mounted into the Dev Container as `.vscode/mcp.json`; its server ID is `qdrant-mcp-server`. Avoid adding a duplicate VS Code MCP entry unless changing this setup.

For manual Cline configuration, see [Cline Qdrant MCP setup](../.devcontainer/cline_mcp_setup.md).

Do not expose local services to untrusted networks. Stop the optional stack when it is not in use:

```bash
docker compose -f .devcontainer/docker-compose.yml down
```

## 5. Work with concepts and notebooks

- Start with `docs/index.md`; identify which example statements do not apply to the actual project.
- Copy `docs/notebooks/experiment_template.ipynb` when planning an experiment.
- Use synthetic or appropriately anonymized data. State provenance, privacy handling, parameters, and limitations.
- Run notebook cells deliberately; do not treat an unexecuted notebook or generated output as evidence.
- Record validated findings in an appropriate knowledge layer and update MkDocs navigation if adding a page.

## 6. Preview the documentation

In VS Code, choose **Run and Debug** and start **MkDocs: serve**. This configuration serves the site on port 8088.

From the repository root in the Dev Container:

```bash
mkdocs serve -a 0.0.0.0:8088
```

Open the forwarded port 8088 in a browser. To verify a static build:

```bash
mkdocs build
```

The Jupyter plugin executes notebooks during documentation builds. The GitHub Pages workflow installs the Python and Kotlin kernels and Java 17 before building, so keep notebook cells reproducible and self-contained.
