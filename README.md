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