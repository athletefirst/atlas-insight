# Naming Convention

Use lowercase `snake_case` for new directories and files in managed documentation and knowledge areas.

Examples:

- `docs/adr/adr_0002_source_versioning.md`
- `docs/glossary/inquiry_assistant_terms.md`
- `docs/notebooks/retrieval_baseline.ipynb`
- `docs/knowledge/policies/policy_template.md`

Use descriptive names that identify the content. Retain conventional fixed names where tooling expects them, such as `README.md`, `LICENSE`, `mkdocs.yml`, and `devcontainer.json`.

Use stable ADR numbers with a short `snake_case` topic. Avoid renaming published knowledge files without updating their links and the MkDocs navigation.

## Language

Write documentation and knowledge content under `docs/` as appropriate for the project audience.
Write comments, configuration, scripts, operational guidance, and other recorded content outside `docs/` in English.
