#!/usr/bin/env python3
"""Extract Ollama model names from a Continue config.yaml and print 'ollama pull <model>' commands.

Usage:
  python3 extract_ollama_pulls.py <path_to_config.yaml>
  python3 extract_ollama_pulls.py <path_to_config.yaml> | sh

Arguments:
  <path_to_config.yaml>  Path to the Continue YAML configuration file.
"""

from pathlib import Path
import sys
import yaml


def extract_models(config_path: Path) -> list[str]:
    data = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return []

    raw_models = data.get("models")
    if not isinstance(raw_models, list):
        return []

    models: list[str] = []
    for item in raw_models:
        if not isinstance(item, dict):
            continue
        if item.get("provider") == "ollama":
            model_name = item.get("model")
            if isinstance(model_name, str) and model_name.strip():
                cleaned = model_name.strip()
                if cleaned not in models:
                    models.append(cleaned)

    return models


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 extract_ollama_pulls.py <path_to_config.yaml>", file=sys.stderr)
        return 1

    config_path = Path(sys.argv[1])
    if not config_path.is_file():
        print(f"File not found: {config_path}", file=sys.stderr)
        return 1

    for model in extract_models(config_path):
        print(f"ollama pull {model}")

    print("")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
