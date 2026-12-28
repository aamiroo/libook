# Dance with Linux — mdBook conversion

Automated conversion of *Dance with Linux* (Sahar Shaker, PDF, 198 pages)
into an [mdBook](https://rust-lang.github.io/mdBook/) project — now with
embedded screenshots, cleaned-up Persian text, and a proper RTL theme.

## How to build

```bash
cargo install mdbook          # one-time, if you don't have it
cd dance-with-linux-book
mdbook build                  # outputs to ./book
mdbook serve                  # preview locally at http://localhost:3000
```

## What's new in this pass

### 1. Images
- Extracted 77 real screenshots/diagrams from the PDF (filtered out ~1150
  decorative icons, bullet dots, and transparency masks by size/color).
- Each image was matched back to the page it appeared on and embedded at
  the end of the matching section, in `src/images/`.
- Images render in a responsive card grid (rounded corners, shadow,
  hover zoom) via `.figure-row` in the CSS.

### 2. Persian text cleanup
- **Lam-alef ("لا") reversal bug**: the original PDF's fonts extract this
  ligature backwards, turning e.g. حالا → حاال, الان → االن, اصلا → اصال.
  Built a frequency-checked dictionary (~30 words) of the most common
  affected words in this book and corrected them throughout
  (`persian_fix.py` → `LAM_ALEF_FIXES`).
- **Word spacing at script boundaries**: fixed missing spaces where Persian
  text ran directly into English words/commands (e.g. `میکنیدshell` →
  `میکنید shell`).
- **Punctuation spacing**: removed incorrect spaces before ، . ؟ ! ؛ and
  added spaces after them where missing (colon left alone to avoid
  breaking `:)`-style emoticons in the author's asides).
- **ZWNJ (half-space) fixes**: rejoined verb prefixes (می‌/نمی‌) and plural
  or comparative suffixes (‌ها/‌های/‌تر/‌ترین) with a proper zero-width
  non-joiner instead of a full space, which is how correct Persian
  typography renders these.
- **Arabic → Persian letterforms**: normalized stray ي/ك/ة (Arabic) to
  ی/ک/ه (Persian), and Arabic-Indic digits to Latin digits for consistency
  with the rest of the book.

### 3. UI / theme
- New `theme/custom.css`: Vazirmatn Persian web font, proper RTL layout
  for body text/sidebar/search, code blocks forced LTR + monospace
  (Fira Code) so shell commands stay readable, styled blockquotes,
  right-side accent borders on headings, responsive image grid, and a
  dark mode (`navy`) option.
- `book.toml`: added search (with Persian-friendly boost settings),
  collapsible sidebar sections, disabled the (irrelevant) code playground.

## Structure

- `book.toml` — `language = "fa"`, `text-direction = "rtl"`, search & theme config
- `theme/custom.css` — RTL styling, fonts, image grid, code block handling
- `src/images/` — 77 extracted screenshots, named `pPAGE-N.png`
- `src/front-matter.md` — dedication, author's note, disclaimer, FAQ
- `src/part1/` — فصل اول: تولد گنو/لینوکس (intro, history, installing Linux)
- `src/part2/` — فصل دوم: قلب لینوکس (shell, commands, options, basic commands)
- `src/part3/` — فصل سوم: شل‌اسکریپت‌نویسی (shell scripting)
- `src/SUMMARY.md` — nested table of contents, built from the book's own TOC

## Known remaining limitations

This is still a **best-effort automated pipeline**, not a manual
transcription — worth a skim before publishing:

- **Numbered steps** (`-1`, `-2`, `-3` in the PATH/kernel sections) are
  still folded into prose instead of Markdown ordered lists.
- **Shell commands** are inline in the text rather than in fenced
  ```code blocks```. Since the original commands are visually distinct in
  the PDF but not tagged as such in the extracted text, a few may still
  need manual wrapping for readability.
- **Lam-alef fixes are dictionary-based**, covering the ~30 most frequent
  affected words. Less common words with the same bug (rare in this book)
  may still appear reversed — search the text for `اال` if you spot one.
- **Image placement** is per-section (grouped at the end of the section
  they occurred in), not inline at the exact paragraph — since the PDF's
  visual layout doesn't map 1:1 to linear text flow.

Happy to do another pass on any of these — e.g. converting commands to
fenced code blocks, or restructuring numbered lists — just say the word.
