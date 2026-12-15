#!/usr/bin/env bash
# Builds a clean hand-off zip: only the website files, no Git history, no tooling.
# Usage: bash scripts/export.sh [name]     -> dist/<name>.zip
set -euo pipefail
cd "$(dirname "$0")/.."
NAME="${1:-website}"
rm -rf dist && mkdir -p "dist/$NAME"
cp -r site/. "dist/$NAME/"
cp -r deploy "dist/$NAME/_deploy-config"
cp deploy/HANDOFF.md "dist/$NAME/README.md"
(cd dist && zip -qr "$NAME.zip" "$NAME")
echo "dist/$NAME.zip"
unzip -l "dist/$NAME.zip" | grep -E '\.git/' && { echo "ERROR: git data in zip"; exit 1; } || echo "OK: no git history inside"
