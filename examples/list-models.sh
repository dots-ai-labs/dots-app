#!/usr/bin/env bash
# List the DOTs model catalog.
# The catalog endpoint is public: no wallet and no signature are needed.
# Full reference: ../docs/api.md

set -euo pipefail

if command -v jq >/dev/null 2>&1; then
  echo "Model count:"
  curl -s https://dots.pm/v1/models | jq '.data | length'
  echo "First five models:"
  curl -s https://dots.pm/v1/models | jq '.data[:5] | .[] | {id, owned_by, context_length}'
else
  curl -s https://dots.pm/v1/models
fi
