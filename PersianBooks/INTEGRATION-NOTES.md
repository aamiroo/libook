# PersianBooks — C book integration patch

Apply this patch by extracting the archive into the existing `PersianBooks/` project root, preserving directory paths.

Then run:

```bash
./scripts/build-books.sh
```

The patch adds `library/books/c` as an independent English/LTR mdBook, registers it in `library/books.json`, updates the generated catalog source pages, and makes the validator respect each book's configured language/direction instead of assuming every book is Persian/RTL.

The build script copies the shared reader theme into the C book automatically. The original C source chapters, mdBook compatibility preprocessor, admonition stylesheet, README, GPL license, and improvement notes are preserved.

A cover image was not present in the supplied C-book archive, so the catalog uses its existing generic book-cover placeholder.
