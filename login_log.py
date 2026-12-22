"""Summarize login events from a CSV file. Uses only the Python standard library."""

import argparse
import csv
from collections import Counter
from pathlib import Path


def read_events(path):
    """Read valid rows and count rows with missing or unknown values."""
    events = []
    skipped = 0
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"timestamp", "username", "status"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV needs timestamp, username and status columns.")
        for row in reader:
            timestamp = (row.get("timestamp") or "").strip()
            username = (row.get("username") or "").strip()
            status = (row.get("status") or "").strip().lower()
            if not timestamp or not username or status not in {"success", "failed"}:
                skipped += 1
                continue
            events.append({"timestamp": timestamp, "username": username, "status": status})
    return events, skipped


def summarize(events):
    """Count statuses and failed attempts per username."""
    statuses = Counter(event["status"] for event in events)
    failures = Counter(event["username"] for event in events if event["status"] == "failed")
    return statuses, failures


def main():
    parser = argparse.ArgumentParser(description="Summarize a login events CSV file.")
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).parent / "sample_log.csv")
    parser.add_argument("--threshold", type=int, default=3,
                        help="Flag usernames with at least this many failures (default: 3)")
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error("threshold must be at least 1")
    try:
        events, skipped = read_events(args.file)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(1, f"Could not read log: {error}\n")
    statuses, failures = summarize(events)
    print("Login Log Explorer")
    print(f"Total events: {len(events)}")
    print(f"Successful: {statuses['success']}")
    print(f"Failed: {statuses['failed']}")
    print(f"Skipped rows: {skipped}")
    print(f"\nUsers with at least {args.threshold} failed attempts:")
    flagged = [(user, count) for user, count in failures.most_common() if count >= args.threshold]
    for user, count in flagged:
        print(f"- {user}: {count}")
    if not flagged:
        print("None")


if __name__ == "__main__":
    main()
