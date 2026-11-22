#!/usr/bin/env python3
"""Deterministic source inventory + lexical similarity for the two book repos.

No third-party packages. Run from the workspace root:
    python3 analysis/analyze_sources.py
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "gnulinux_intro"
B = ROOT / "linuxandlife"
OUT = ROOT / "analysis"

FRONTMATTER = re.compile(r"\A\s*---\n(.*?)\n---\s*\n", re.S)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
MD_IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)")
HTML_IMG = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)", re.I)
HTML_LINK = re.compile(r"<a\b[^>]*?\bhref\s*=\s*[\"']([^\"']+)", re.I)
TAG = re.compile(r"<[^>]+>")
WORD = re.compile(r"[\w][\w’\-]*", re.UNICODE)


def discover(repo: str) -> list[Path]:
    if repo == "gnulinux_intro":
        files = sorted((A / "src").rglob("*.md"))
    else:
        files = sorted(
            p for p in (B / "src" / "documents").rglob("*")
            if p.is_file() and (p.name.endswith(".md") or p.name.endswith(".eco"))
        )
    return files


def strip_markup(text: str) -> str:
    text = FRONTMATTER.sub("", text)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = TAG.sub(" ", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_`#|>~]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def doc_record(path: Path, repo: str) -> dict:
    raw = path.read_text(errors="replace")
    m = FRONTMATTER.match(raw)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"').strip("'")
    body = FRONTMATTER.sub("", raw)
    fence_lines = [ln for ln in body.splitlines() if ln.strip().startswith("```")]
    headings = []
    in_fence = False
    for ln in body.splitlines():
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            h = HEADING.match(ln)
            if h:
                headings.append({"level": len(h.group(1)), "title": h.group(2).strip()})
    images = sorted(set(MD_IMG.findall(body) + HTML_IMG.findall(body)))
    links = sorted(set(MD_LINK.findall(body) + HTML_LINK.findall(body)))
    text = strip_markup(raw)
    rel = path.relative_to(ROOT).as_posix()
    return {
        "repo": repo,
        "path": rel,
        "kind": ("layout" if "/layouts/" in rel else "partial" if "/partials/" in rel
                 else "index" if path.name in {"SUMMARY.md", "index.md", "index.html.md"}
                 else "page" if not any(x in rel for x in ("/chapters/", "/part1/", "/part2/", "/part3/"))
                 else "chapter"),
        "title": meta.get("title") or (headings[0]["title"] if headings else path.stem),
        "chapter": meta.get("chapter"),
        "order": meta.get("order"),
        "chars": len(text),
        "words": len(WORD.findall(text)),
        "headings": headings,
        "fence_markers": len(fence_lines),
        "tables": sum(1 for ln in body.splitlines() if ln.lstrip().startswith("|")),
        "images": images,
        "links": links,
        "text": text,
    }


def tokens(text: str) -> Counter[str]:
    words = [w.lower() for w in WORD.findall(text) if len(w) > 1]
    out = Counter(words)
    for w in words:
        if len(w) >= 5:
            for i in range(len(w) - 3):
                out["<<" + w[i:i + 4]] += 1
    return out


def similarity(docs: list[dict]) -> list[dict]:
    # Aggregator/template files repeat whole-site text and swamp real matches.
    docs = [
        d for d in docs
        if d["repo"] == A.name
        or (d["kind"] in {"chapter", "page", "index"} and not d["path"].endswith(".eco"))
    ]
    tfs = [tokens(d["text"]) for d in docs]
    df = Counter()
    for tf in tfs:
        df.update(tf.keys())
    n = len(docs)
    vecs = []
    for tf in tfs:
        vec = {}
        for term, count in tf.items():
            idf = math.log((n + 1) / (df[term] + 1)) + 1
            vec[term] = (1 + math.log(count)) * idf
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1
        vecs.append({k: v / norm for k, v in vec.items()})
    pairs = []
    for i, a in enumerate(docs):
        if a["repo"] != A.name:
            continue
        va = vecs[i]
        for j, b in enumerate(docs):
            if b["repo"] != B.name:
                continue
            vb = vecs[j]
            left, right = (va, vb) if len(va) <= len(vb) else (vb, va)
            score = sum(w * right.get(t, 0.0) for t, w in left.items())
            if score <= 0:
                continue
            shared = [t for t in left if t in right and not t.startswith("<<")]
            shared.sort(key=lambda t: left[t] * right[t], reverse=True)
            pairs.append({
                "a": a["path"], "b": b["path"], "score": round(score, 4),
                "shared_terms": shared[:12],
            })
    pairs.sort(key=lambda p: p["score"], reverse=True)
    return pairs[:80]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    docs = [doc_record(p, "gnulinux_intro") for p in discover("gnulinux_intro")]
    docs += [doc_record(p, "linuxandlife") for p in discover("linuxandlife")]
    compact = [{k: v for k, v in d.items() if k != "text"} for d in docs]
    (OUT / "source_inventory.json").write_text(
        json.dumps(compact, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    sims = similarity(docs)
    (OUT / "similarity.json").write_text(
        json.dumps(sims, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    lines = [
        "# Deterministic source inventory",
        "",
        f"Documents: {len(docs)} "
        f"(gnulinux_intro={sum(d['repo'] == 'gnulinux_intro' for d in docs)}, "
        f"linuxandlife={sum(d['repo'] == 'linuxandlife' for d in docs)}).",
        "",
        "| Repo | Path | Title | Words | Headings | Code fences | Tables | Images | Links |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for d in docs:
        lines.append(
            "| {repo} | `{path}` | {title} | {words} | {h} | {f} | {t} | {i} | {l} |".format(
                repo=d["repo"], path=d["path"], title=d["title"].replace("|", "\\|"),
                words=d["words"], h=len(d["headings"]), f=d["fence_markers"] // 2,
                t=d["tables"], i=len(d["images"]), l=len(d["links"]),
            )
        )
    lines += ["", "# Top cross-repository lexical similarities", "",
              "| Score | gnulinux_intro | linuxandlife | Shared terms |",
              "|---:|---|---|---|"]
    for p in sims:
        lines.append(
            f"| {p['score']:.4f} | `{p['a']}` | `{p['b']}` | "
            + ", ".join(f"`{t[2:] if t.startswith('<<') else t}`" for t in p["shared_terms"][:6]) + " |"
        )
    (OUT / "source_inventory.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT / 'source_inventory.md'} ({len(docs)} docs, {len(sims)} similarity pairs)")


if __name__ == "__main__":
    main()
