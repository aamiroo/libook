# c-pocket-reference

`c-pocket-reference` is an mdBook-based edition of *C Quick Syntax Reference* by Mikael Olsson. It provides a concise, chapter-by-chapter reference to C syntax and core language concepts.

## Prerequisites

- [mdBook](https://rust-lang.github.io/mdBook/guide/installation.html) 0.5.x
- Python 3

## Quick start

Build the static site:

```sh
mdbook build
```

Serve locally with live reload:

```sh
mdbook serve
```

The build output is written to `book/` and is ignored by git.

## Project structure

```text
.
├── book.toml                          # mdBook configuration
├── src/                               # Markdown source chapters
├── scripts/
│   └── mdbook-compat-preprocess.py    # Admonition/TOC compatibility preprocessor
├── .github/workflows/build.yml        # CI build check
├── IMPROVEMENTS.md                    # Editorial/content backlog
└── README.md
```

## Notes

- This repository uses `scripts/mdbook-compat-preprocess.py` to render `admonish` blocks and `<!-- toc -->` markers for mdBook 0.5.x compatibility.
- Generated files under `book/` should not be committed.

## Contributing

1. Edit or add Markdown files in `src/`.
2. Update `src/SUMMARY.md` when adding or renaming chapters.
3. Run `mdbook build` before opening a PR.

## License

Licensed under the [GNU General Public License v3.0](./LICENSE).