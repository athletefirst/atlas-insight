#!/usr/bin/env sh
# Pull Ollama models listed in a configuration file (one model per line).
# Ignores blank lines, comments starting with '#', and surrounding whitespace.
# Usage: pull-models.sh [path/to/models-file]
set -eu

MODELS_FILE="${1:-/etc/ollama/ollama-models.txt}"

if [ ! -f "$MODELS_FILE" ]; then
  echo "Models file not found: $MODELS_FILE" >&2
  exit 1
fi

while IFS= read -r line || [ -n "$line" ]; do
  model="$(printf '%s\n' "$line" | sed 's/#.*//' | xargs)"
  [ -z "$model" ] && continue

  echo "Pulling model: $model"
  ollama pull "$model"
done < "$MODELS_FILE"
