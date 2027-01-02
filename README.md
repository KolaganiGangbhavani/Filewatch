# FileWatch: File Integrity Monitor

Monitors files for unauthorized changes. Only scan systems you own or have written permission to test.

## What it does
Computes SHA-256 hashes for files in test_folder using Python hashlib.
Changing even one character in a file produces a completely different hash.
Missing files are handled without crashing.
## How to use

Create a baseline:
python filewatch.py baseline test_folder

Check for changes:
python filewatch.py check test_folder

It reports added, modified, and deleted files.
## Real-time Monitor

Watch test_folder continuously:

python monitor.py watch test_folder 5
It checks every 5 seconds and prints MODIFIED in yellow, ADDED in green, and DELETED in red. All events are saved with time in filewatch.log. Press Ctrl+C to stop.
## Dashboard and Report

Run: python dashboard.py
It creates dashboard.html and report.txt from filewatch.log.

## Limitations

- It checks only one folder at a time.
- Very large files take more time to hash.
- The dashboard must be refreshed manually.