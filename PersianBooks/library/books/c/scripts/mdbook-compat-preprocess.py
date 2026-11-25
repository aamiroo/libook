#!/usr/bin/env python3
"""Compatibility preprocessor for mdBook 0.5.x.

Handles the small subset of mdbook-admonish and mdbook-toc syntax used in this
repository, avoiding binary incompatibilities between mdBook 0.5.x and older
preprocessor releases.
"""
from __future__ import annotations

import json
import re
import sys
from typing import Any

ADMONISH_RE = re.compile(r"^```admonish(?:\s+(.*?))?\s*$")
FENCE_RE = re.compile(r"^(```+|~~~+)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)(?:\s+#+)?\s*$")


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text)
    text = re.sub(r"^-+|-+$", "", text)
    return text or "admonition"


def parse_admonish_info(info: str | None) -> tuple[str, str | None, str | None, bool]:
    info = (info or "").strip()
    if not info:
        return "note", None, None, False

    # First token is directive unless it looks like key=value.
    parts = info.split(None, 1)
    directive = "note"
    rest = info
    if parts:
        first = parts[0]
        if "=" not in first:
            directive = first
            rest = parts[1] if len(parts) > 1 else ""

    title = None
    ident = None
    collapsible = False

    # key="value" or key=value, comma or whitespace separated
    for m in re.finditer(r'(\w+)=(?:"([^"]*)"|(\S+))', rest):
        key = m.group(1)
        val = m.group(2) if m.group(2) is not None else m.group(3)
        if key == "title":
            title = val
        elif key == "id":
            ident = val
        elif key == "collapsible" and val.lower() == "true":
            collapsible = True

    if title is None:
        # Remaining non-kv text can be treated as title.
        remainder = re.sub(r'\w+=(?:"[^"]*"|\S+)', "", rest).strip().strip(",").strip()
        if remainder:
            title = remainder

    return directive, title, ident, collapsible


def default_title(directive: str) -> str:
    titles = {
        "tldr": "TL;DR",
        "faq": "FAQ",
    }
    return titles.get(directive.lower(), directive.replace("-", " ").title())


def render_admonish(directive: str, title: str | None, ident: str | None, collapsible: bool, body: str) -> str:
    title = title or default_title(directive)
    ident = ident or f"admonition-{slugify(title)}"
    title_id = f"{ident}-title"
    classes = f"admonition admonish-{directive.lower()}"
    # mdbook-admonish v3 structure
    open_tag = "<details" if collapsible else "<div"
    close_tag = "</details>" if collapsible else "</div>"
    title_tag = "summary" if collapsible else "div"
    title_close = "</summary>" if collapsible else "</div>"
    body = body.rstrip("\n")
    # Keep body as markdown; mdBook will process HTML blocks containing markdown
    # when separated by blank lines.
    return (
        f'\n{open_tag} id="{ident}" class="{classes}" role="note" aria-labelledby="{title_id}">\n'
        f'<{title_tag} class="admonition-title">\n'
        f'<div id="{title_id}">\n\n'
        f"{title}\n\n"
        f"</div>\n"
        f'<a class="admonition-anchor-link" href="#{ident}"></a>\n'
        f"{title_close}\n"
        f"<div>\n\n"
        f"{body}\n\n"
        f"</div>\n"
        f"{close_tag}\n"
    )


def transform_admonish(content: str) -> str:
    lines = content.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = ADMONISH_RE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        directive, title, ident, collapsible = parse_admonish_info(m.group(1))
        i += 1
        body_lines: list[str] = []
        while i < len(lines) and lines[i].strip() != "```":
            body_lines.append(lines[i])
            i += 1
        if i < len(lines) and lines[i].strip() == "```":
            i += 1
            out.append(render_admonish(directive, title, ident, collapsible, "\n".join(body_lines)).rstrip("\n"))
        else:
            # Unclosed fence: leave as-is
            out.append(lines[i - len(body_lines) - 1])
            out.extend(body_lines)
    return "\n".join(out) + ("\n" if content.endswith("\n") else "")


def make_toc(content: str) -> str:
    headings: list[tuple[int, str, str]] = []
    in_fence = False
    fence_marker = ""
    for line in content.splitlines():
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
            elif line.strip().startswith(fence_marker):
                in_fence = False
            continue
        if in_fence:
            continue
        hm = HEADING_RE.match(line)
        if not hm:
            continue
        level = len(hm.group(1))
        text = hm.group(2).strip()
        if level < 2 or level > 4:
            continue
        anchor = slugify(text)
        headings.append((level, text, anchor))

    if not headings:
        return ""
    # Normalize to minimum level present
    min_level = min(l for l, _, _ in headings)
    items = []
    for level, text, anchor in headings:
        indent = "  " * (level - min_level)
        items.append(f"{indent}- [{text}](#{anchor})")
    return "\n".join(items)


def transform_toc(content: str) -> str:
    if "<!-- toc -->" not in content:
        return content
    toc = make_toc(content)
    # Replace each marker; usually one.
    return content.replace("<!-- toc -->", toc if toc else "", 1)


def transform_content(content: str) -> str:
    content = transform_admonish(content)
    content = transform_toc(content)
    return content


def walk_items(items: list[Any]) -> None:
    for item in items:
        if not isinstance(item, dict):
            continue
        if "Chapter" in item and isinstance(item["Chapter"], dict):
            ch = item["Chapter"]
            if isinstance(ch.get("content"), str):
                ch["content"] = transform_content(ch["content"])
            if isinstance(ch.get("sub_items"), list):
                walk_items(ch["sub_items"])
        # mdBook 0.5 may use different shapes; handle common ones.
        for key in ("items", "sub_items"):
            if key in item and isinstance(item[key], list):
                walk_items(item[key])


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "supports":
        # mdbook preprocessor supports <renderer>
        renderer = sys.argv[2] if len(sys.argv) > 2 else ""
        return 0 if renderer == "html" else 1

    data = sys.stdin.read()
    if not data.strip():
        return 0
    obj = json.loads(data)

    if isinstance(obj, list) and len(obj) == 2:
        # mdBook 0.4 protocol: [context, book]
        context, book = obj
        if isinstance(book, dict):
            if "sections" in book and isinstance(book["sections"], list):
                walk_items(book["sections"])
            elif "items" in book and isinstance(book["items"], list):
                walk_items(book["items"])
        json.dump(book, sys.stdout)
        return 0

    if isinstance(obj, dict) and "book" in obj:
        # mdBook 0.5 protocol: single object
        book = obj["book"]
        if isinstance(book, dict):
            if "items" in book and isinstance(book["items"], list):
                walk_items(book["items"])
            elif "sections" in book and isinstance(book["sections"], list):
                walk_items(book["sections"])
        json.dump(book, sys.stdout)
        return 0

    # Unknown format: pass through unchanged
    sys.stdout.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
