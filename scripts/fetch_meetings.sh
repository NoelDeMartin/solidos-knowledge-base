#!/usr/bin/env bash
set -euo pipefail

# Placeholder: fetch meeting notes or pod exports and store them under raw/meetings.
# Future implementation can normalize notes into plain text, date them, and preserve provenance.

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$ROOT/raw/meetings"

echo "Meeting fetch is not yet configured. Add a pod export command here and save outputs to $ROOT/raw/meetings/."
