# Mermaid Example

This illustrative flowchart shows a simple review workflow. It is an example of Mermaid syntax, not an approved project process.

```mermaid
flowchart TD
    A[Receive inquiry] --> B[Find relevant guidance]
    B --> C{Is the guidance sufficient?}
    C -->|Yes| D[Prepare a source-backed draft]
    C -->|No| E[Escalate for review]
    D --> F[Human review]
    E --> F
    F --> G[Respond to the inquiry]
```
