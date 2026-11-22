#!/usr/bin/env python3
"""Deprecated guard: the previous version concatenated source documents.

Do not run an automatic source-to-chapter concatenation. The Markdown files in
library/books/linux/src are the editorial book manuscript. Update them through
content editing and keep source mapping in 92-source-attribution.md.
"""
raise SystemExit(
    "consolidate.py is intentionally disabled: its former behavior appended "
    "source documents one after another. The unified manuscript is now the "
    "canonical source. Edit the chapters directly, then run build-books.sh."
)
