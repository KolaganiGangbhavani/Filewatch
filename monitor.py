import os
import sys
import time
import json
import hashlib
import logging
import fnmatch

logging.basicConfig(filename="filewatch.log", level=logging.INFO, format="%(asctime)s - %(message)s")

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

try:
    with open("config.json") as f:
        IGNORE = json.load(f)["ignore"]
except Exception:
    IGNORE = ["*.tmp", ".git"]

def is_ignored(path):
    name = os.path.basename(path)
    parts = path.split(os.sep)
    return any(fnmatch.fnmatch(name, p) or p in parts for p in IGNORE)

def get_hash(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except Exception as e:
        logging.warning(f"ERROR reading {path}: {e}")
        return None

def scan(folder):
    files = {}
    for root, dirs, filenames in os.walk(folder):
        dirs[:] = [d for d in dirs if not is_ignored(d)]
        for name in filenames:
            path = os.path.join(root, name)
            if not is_ignored(path):
                h = get_hash(path)
                if h:
                    files[path] = h
    return files

def alert(color, message):
    print(f"{color}{message}{RESET}")
    logging.info(message)

def watch(folder, interval):
    print(f"Watching {folder} every {interval} seconds. Press Ctrl+C to stop.")
    old_files = scan(folder)
    try:
        while True:
            time.sleep(interval)
            new_files = scan(folder)
            for path in new_files:
                if path not in old_files:
                    alert(GREEN, f"ADDED: {path}")
                elif new_files[path] != old_files[path]:
                    alert(YELLOW, f"MODIFIED: {path}")
            for path in old_files:
                if path not in new_files:
                    alert(RED, f"DELETED: {path}")
            old_files = new_files
    except KeyboardInterrupt:
        print("\nMonitoring stopped cleanly.")

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "watch":
        folder = sys.argv[2]
        interval = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        watch(folder, interval)
    else:
        print("Usage: python monitor.py watch <folder> <seconds>")