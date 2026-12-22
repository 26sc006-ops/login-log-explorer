# Login Log Explorer

A small Python project for learning how login logs can be summarized. It reads a CSV file, counts login results, and lists usernames with repeated failed attempts.

## What it does

- Reads login events from a CSV file.
- Counts successful and failed logins.
- Shows usernames with at least a chosen number of failures.
- Skips rows with missing values or an unknown status.

The included data is fictional and safe to experiment with. A repeated failure can have ordinary causes, such as a mistyped password. The count alone does not prove an attack.

## Run it

You need Python 3. Run these commands from the project folder.

```bash
python login_log.py
```

On some computers, use `python3` instead of `python`.

Example output

```text
Login Log Explorer
Total events: 7
Successful: 3
Failed: 4
Skipped rows: 0

Users with at least 3 failed attempts:
- sam: 3
```

Try a different limit or CSV file.

```bash
python login_log.py --threshold 2
python login_log.py sample_log.csv --threshold 4
```

The CSV needs the columns `timestamp,username,status`. Status must be `success` or `failed`. The program treats timestamps as text and counts failures across the whole file.

## Files

| File | Purpose |
| --- | --- |
| `login_log.py` | Reads and summarizes the log |
| `sample_log.csv` | Fictional example events |
| `test_login_log.py` | Checks the main functions |

## Run the tests

```bash
python -m unittest -v
```

## What I practiced

This project uses Python's CSV reader, dictionaries, counters, command-line arguments, and basic tests. A possible next step is to group failures by time so the summary can show short bursts.

Use sample or anonymized logs when experimenting. Avoid uploading real usernames or private logs to a public repository.
