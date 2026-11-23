#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if ! command -v mdbook >/dev/null 2>&1; then
  echo "mdbook not found. Install with: cargo install mdbook --locked" >&2
  exit 1
fi

python3 scripts/prepare_catalog.py

# Keep the canonical shared reader theme in library/theme/ and stage it inside
# each mdBook root so mdBook can package its assets without external paths.
cp library/theme/custom.css catalog/theme/reader.css
cp library/theme/custom.js catalog/theme/reader.js

# The library home, catalog and book detail pages are themselves one mdBook.
mkdir -p public
mdbook build catalog --dest-dir public

# Each registered book remains an independent mdBook reader under the same site.
BOOKS_RAW="$(python3 -c 'import json,sys; d=json.load(open("library/books.json")); books=d.get("books",[]);
if not books: sys.exit("no books registered")
for b in books: print(b["id"] + "\t" + b["path"])')"
while IFS=$'\t' read -r id dir; do
  [ -n "$id" ] || continue
  echo "==> building book: $id ($dir)"
  mkdir -p "$dir/theme"
  cp library/theme/custom.css "$dir/theme/custom.css"
  cp library/theme/custom.js "$dir/theme/custom.js"
  mdbook build "$dir" --dest-dir "$ROOT/public/books/$id"
done <<< "$BOOKS_RAW"

python3 scripts/validate.py

echo "Site ready: $ROOT/public/index.html"
