# Setup & Health-Check Checklist

!!! info "📌 Purpose of This Document"
    - **For Developers (Humans)**: Step-by-step setup and verification guide for bringing up the platform (Host Ollama + Docker Compose + VS Code Dev Container + Qdrant MCP + MkDocs) and confirming end-to-end connectivity.
    - **For AI Agents (Cline)**: Automated health-check and diagnostic runbook aligned with `@operations/ai_development_pipeline.md` for verifying service and MCP server readiness before development or when troubleshooting issues.

Resolve the Atlas repository root as the directory containing `README.md`, `docs/`, `src/`, and `tests/`. Depending on the environment, it may be the opened repository itself, `atlas/`, or `code/atlas/`. Run repository commands from that root; the included Dev Container mounts it at `/home/vscode/dev/code/atlas`.

---

## Step 1: Prepare & Verify Ollama on the Host OS

Run Ollama natively on the host machine to take full advantage of GPU or Apple Silicon (Metal) acceleration[cite: 3, 4].

- [ ] **1-1. Install and verify Ollama**
  - Ensure the Ollama daemon/service is running on the host OS.
  - Run the following on the host terminal and confirm version output and API response:
    ```bash
    ollama --version
    curl -s http://localhost:11434/api/tags | head -c 200
    ```
- [ ] **1-2. Pull required models**
  - Pull the embedding model:
    ```bash
    ollama pull bge-m3              # Embedding model (1024 dimensions)
    ```
  - Select inference models based on the host's GPU capability and available memory:
    - **No usable GPU / CPU-only**: Start with `qwen2.5:7b`; skip the 14B coding model unless the host has sufficient memory and acceptable latency.
    - **Discrete GPU or Apple Silicon**: Start with `qwen2.5:7b`; add `qwen2.5-coder:14b` when VRAM or unified memory is sufficient.
    - **Intel integrated GPU (Iris)**: Test `gemma4:12b` for Plan mode, `gemma4:e4b` as a lighter fallback, and `qwen3.5:9b` for Act mode.
  - Pull and compare only the candidates selected for the host:
    ```bash
    ollama pull qwen2.5:7b
    ollama pull qwen2.5-coder:14b
    ollama pull gemma4:12b
    ollama pull gemma4:e4b
    ollama pull qwen3.5:9b
    ```
  - Run `ollama list` and verify the models are present.

---

## Step 2: Verify Repository Layout & Configuration Files

Confirm that all required files and directories are placed in their expected locations using **lowercase snake_case (`_`)**[cite: 3, 4].

- [ ] **2-1. Docker & MCP Server Stack**
  - [ ] `docker-compose.yml` (defines `dev`, `qdrant`, `open-webui`, and `mcp-qdrant`)
  - [ ] `dev/Dockerfile` (Python + OpenJDK 17 + Kotlin LSP + PDF export libraries & fonts)
  - [ ] `dev/requirements_dev.txt` (`jupyter`, `qdrant-client`, `ollama`, `mkdocs-material`, `mkdocs-jupyter`, `mkdocs-with-pdf`, etc.)
  - [ ] `mcp-qdrant/server.py` (FastMCP server integrated with host Ollama)
- [ ] **2-2. AI Agent Configuration & Instructions**
  - [ ] `dev/.vscode/mcp.json` (Copilot SSE connection config: `http://mcp-qdrant:8000/sse`)
  - [ ] `cline_mcp_settings.json` (Cline SSE connection config for `atlas-qdrant`)
  - [ ] `.devcontainer/dev/rules/copilot-instructions.md` (mounted as Copilot instructions)
  - [ ] `.devcontainer/dev/rules/.clinerules` (mounted as Cline rules)
- [ ] **2-3. Documentation & Knowledge Layers (MkDocs)**
  - [ ] `mkdocs.yml` (site navigation, notebook rendering, and PDF export config)
  - [ ] `docs/index.md` (project-specific vision and goals)
  - [ ] `operations/ai_development_pipeline.md` (platform specification & workflow guide)
  - [ ] `operations/setup_checklist.md` (this checklist)
  - [ ] `docs/knowledge/policies/` and `docs/knowledge/catalog/` directories exist

---

## Step 3: Build & Start Docker Compose Services

Run these commands from the repository root (where `docker-compose.yml` is located)[cite: 4].

- [ ] **3-1. Build and start all containers in detached mode**
  ```bash
  docker compose up -d --build

```

* [ ] **3-2. Verify all four containers are running**
```bash
docker compose ps

```


* Confirm `dev`, `qdrant`, `open-webui`, and `mcp-qdrant` are all in `Up` (`running`) state.


* [ ] **3-3. Check `mcp-qdrant` startup logs**
```bash
docker logs mcp-qdrant

```


* Confirm dependencies finish installing and Uvicorn starts listening without crashing.


* [ ] **3-4. Verify Web UIs in your host browser**
* [ ] **Qdrant Dashboard**: [http://localhost:6333/dashboard](http://localhost:6333/dashboard) loads cleanly.
* [ ] **Open WebUI**: [http://localhost:3080](http://localhost:3080) loads and lists host Ollama models (such as `qwen2.5:7b`).



---

## Step 4: Verify AI Integration Inside VS Code (Dev Container)

Attach VS Code to the `dev` container and open the workspace folder inside the container before running checks.

* [ ] **4-1. Test inter-service connectivity from inside `dev**`
* Run the following inside the `dev` container terminal and verify expected responses:
```bash
# Host Ollama connectivity
curl -s [http://host.docker.internal:11434/api/tags](http://host.docker.internal:11434/api/tags) | head -c 100
# Qdrant connectivity
curl -s http://qdrant:6333/collections
# MCP server SSE endpoint header check
curl -I -m 3 http://mcp-qdrant:8000/sse

```




* [ ] **4-2. Verify GitHub Copilot MCP connection**
* Open `dev/.vscode/mcp.json` and confirm the `"qdrant"` server status shows **`Running`**.
* Confirm `qdrant_store` and `qdrant_find` appear in Copilot Chat (`Agent` mode) tools.


* [ ] **4-3. Verify Cline MCP connection & Auto-approve settings**
* Register `http://mcp-qdrant:8000/sse` in Cline's `cline_mcp_settings.json` and confirm the server is connected (green indicator).
* Use the following Cline MCP configuration:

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

* In Cline's **Auto-approve** settings, enable at least the following so design lookup and memory retrieval run smoothly:
* [ ] `Read project files`
* [ ] `Use MCP servers` (`qdrant_find` / `qdrant_store`)





---

## Step 5: Verify MkDocs Live Preview & PDF Export

Confirm that Markdown documentation and notebooks render properly as both a web site and a PDF.

* [ ] **5-1. Verify live documentation preview**
* Run inside the `dev` container terminal:
```bash
mkdocs serve -a 0.0.0.0:8088

```


* Open [http://localhost:8088](http://localhost:8088) in your host browser and verify navigation and Mermaid diagrams render properly (stop with `Ctrl + C` when done).


* [ ] **5-2. Test batch PDF export**
* Run inside the `dev` container terminal:
```bash
ENABLE_PDF_EXPORT=1 mkdocs build

```


* Confirm the build succeeds without errors and generates `site/pdf/atlas-of-insight.pdf`.
* Open the generated PDF and verify text and CJK characters render without mojibake (garbled characters).



---

## Step 6: Kick Off the Development Loop

Once all checks pass, start the AI-driven workflow in sequence:

1. **Draft the project vision**: Write your system goals, scope, constraints, and open questions in `docs/index.md` (brainstorming with your AI assistant is encouraged).
2. **Phase 0 (Experiment & Evidence)**: Have Copilot (`Agent` mode) reference `@docs/index.md` and `@operations/ai_development_pipeline.md`, run initial experiments in `docs/notebooks/poc_feasibility.ipynb`, and store findings under `[Evidence: ...]` in Qdrant MCP.
3. **Phase 1 (ADRs & Principles)**: Use Copilot to formulate architectural decisions and non-functional requirements, write them to `docs/adr/` and `docs/principles/`, and save each topic to Qdrant MCP.
4. **Phases 2–3 (Detailed Design & Implementation)**: Switch to Cline (`Plan` mode first for feature-level detailed design in `docs/details/`, then `Act` mode for implementation and `pytest` verification).
