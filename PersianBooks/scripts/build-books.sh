#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if ! command -v mdbook >/dev/null 2>&1; then
  echo "mdbook not found. Install with: cargo install mdbook --locked" >&2
  exit 1
fi

python3 scripts/prepare_catalog.py

while IFS=$'\t' read -r id dir; do
  [ -n "$id" ] || continue
  echo "==> building $id ($dir)"
  (cd "$dir" && mdbook build)
done < <(python3 -c 'import json; d=json.load(open("library/books.json")); [print(b["id"] + "\t" + b["path"]) for b in d["books"]]')

python3 scripts/validate.py
