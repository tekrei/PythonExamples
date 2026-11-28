# Log Analyzer

Zero-dependency web server log parser and statistical reporter built with `re`, `collections.Counter`, `json`, and `csv`.

## Run with `uv`

From the repository root:

```bash
uv run log_analyzer/analyze_logs.py
uv run log_analyzer/analyze_logs.py log_analyzer/sample_access.log --json-out summary.json --csv-out parsed.csv
```
