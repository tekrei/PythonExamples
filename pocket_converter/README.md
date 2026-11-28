# PocketConverter

CLI script that converts a Pocket HTML export file into a Netscape-compatible `bookmarks.html` file (supported by Firefox, Chrome, and Safari).

## Run with `uv`

From the repository root:

```bash
uv run pocket_converter/convert.py path/to/ril_export.html
uv run pocket_converter/convert.py path/to/ril_export.html -o my_bookmarks.html
```
