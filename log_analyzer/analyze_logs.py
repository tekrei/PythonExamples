#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Web server access log parser & JSON/CSV report generator using regex and collections.Counter."""

import argparse
import csv
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent

LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<timestamp>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d{3}) (?P<bytes>\d+)$'
)


@dataclass
class LogEntry:
    ip: str
    timestamp: str
    method: str
    path: str
    status: int
    bytes_sent: int


def parse_log_file(log_path: Path) -> list[LogEntry]:
    entries: list[LogEntry] = []
    for line in log_path.read_text(encoding="utf-8").splitlines():
        match = LOG_PATTERN.match(line.strip())
        if match:
            entries.append(
                LogEntry(
                    ip=match.group("ip"),
                    timestamp=match.group("timestamp"),
                    method=match.group("method"),
                    path=match.group("path"),
                    status=int(match.group("status")),
                    bytes_sent=int(match.group("bytes")),
                )
            )
    return entries


def summarize_entries(entries: list[LogEntry]) -> dict[str, object]:
    ip_counts = Counter(e.ip for e in entries)
    path_counts = Counter(e.path for e in entries)
    status_counts = Counter(str(e.status) for e in entries)
    total_bytes = sum(e.bytes_sent for e in entries)

    return {
        "total_requests": len(entries),
        "total_bytes_sent": total_bytes,
        "top_ips": dict(ip_counts.most_common(5)),
        "top_paths": dict(path_counts.most_common(5)),
        "status_codes": dict(sorted(status_counts.items())),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze Common Log Format web server logs.")
    parser.add_argument(
        "log_file",
        nargs="?",
        type=Path,
        default=APP_DIR / "sample_access.log",
        help="Path to access log file (default: sample_access.log)",
    )
    parser.add_argument("--json-out", type=Path, help="Optional path to export JSON summary")
    parser.add_argument("--csv-out", type=Path, help="Optional path to export parsed entries as CSV")
    args = parser.parse_args()

    if not args.log_file.is_file():
        parser.error(f"Log file not found: {args.log_file}")

    entries = parse_log_file(args.log_file)
    summary = summarize_entries(entries)

    print(json.dumps(summary, indent=2))

    if args.json_out:
        args.json_out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"JSON summary written to {args.json_out}")

    if args.csv_out:
        with args.csv_out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f, fieldnames=["ip", "timestamp", "method", "path", "status", "bytes_sent"]
            )
            writer.writeheader()
            for entry in entries:
                writer.writerow(asdict(entry))
        print(f"CSV rows written to {args.csv_out}")


if __name__ == "__main__":
    main()
