# Configure Cline for Qdrant MCP

This guide records the manual Cline setup for the optional Qdrant MCP service in this Dev Container.

## Cline API Configuration

In Cline's **API Configuration**:

- **API Provider:** Ollama
- **Use custom base URL:** Enable this when Cline runs inside the Dev Container, and set the URL to `http://host.docker.internal:11434`. This is the host Ollama endpoint configured for the container environment.
- **Ollama API Key:** Leave empty for a local Ollama installation. Only provide a key when the selected endpoint requires authentication.
- **Model:** Select a chat/generation model that is already available in Ollama. Example candidates from the supplied `ollama list` (not ranked): `qwen3.5:9b`, `gemma4:e4b`, and `qwen2.5-coder:7b`. Availability and suitability depend on the local environment. The `bge-m3` model used by the Qdrant MCP server is for embeddings, not chat.
- **Model Context Window:** Use the context limit supported by the selected model; do not assume one value applies to every model.
- **Request Timeout (ms):** Keep the default initially and increase it only if requests to the selected model time out.
- **Use different models for Plan and Act modes:** Optional; enable only if intentionally configuring different models for those modes.

If Cline runs on the host rather than inside the Dev Container, use `http://localhost:11434` as the Ollama base URL.

## Cline MCP server configuration

In VS Code, open Cline's **MCP Servers** view and select **Configure MCP Servers**. This opens Cline's user settings file, typically:

```text
~/.cline/data/settings/cline_mcp_settings.json
```

In this Dev Container, `~` is the home directory of the user running the Cline extension. This user-specific file is separate from the workspace MCP entry at `.devcontainer/dev/.vscode/mcp.json`.

### Add the Qdrant MCP server

Merge the following entry into the existing top-level `mcpServers` object. Preserve any other configured servers; do not replace the entire settings file.

```json
{
  "mcpServers": {
    "qdrant-mcp-server": {
      "type": "streamableHttp",
      "url": "http://mcp-qdrant:8000/mcp",
      "disabled": false,
      "autoApprove": [
        "search_notes"
      ]
    }
  }
}
```

When Cline runs inside this Dev Container, use the service hostname `mcp-qdrant`. If Cline instead runs on the host, use `http://localhost:8000/mcp`.

Only `search_notes` is auto-approved in this configuration. Keep `store_note` approval-gated because it writes persistent notes to Qdrant.

## Reload and verify

After saving the settings, use Cline's MCP Servers view to reload or reconnect the server. Confirm that `search_notes` and `store_note` appear as available tools, then run a read-only `search_notes` query.

An empty result can still mean the request completed successfully but found no matching notes. Confirm that Cline reports a successful tool call; do not infer connectivity from an empty result alone if the call reports an error.

The current MCP server has no delete tool. Do not create disposable notes just to test writes; only use `store_note` for intended, authorized knowledge.

## Qdrant dashboard

Open the [Qdrant Dashboard](http://localhost:6333/dashboard) in a browser while the Dev Container's Qdrant service is running. The dashboard is exposed on the host's loopback interface only.
