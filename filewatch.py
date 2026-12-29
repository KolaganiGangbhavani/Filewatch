import os
import json
import sys
from hash_files import hash_file

def scan_folder(folder):
    hashes = {}
    for root, dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            relative = os.path.relpath(path, folder)
            hashes[relative] = hash_file(path)
    return hashes

def compare(baseline, current):
    added = [f for f in current if f not in baseline]
    deleted = [f for f in baseline if f not in current]
    modified = [f for f in current if f in baseline and current[f] != baseline[f]]
    return added, modified, deleted

def main():
    if len(sys.argv) < 3:
        print("Usage: python filewatch.py baseline <folder>")
        print("       python filewatch.py check <folder>")
        return

    command = sys.argv[1]
    folder = sys.argv[2]

    if command == "baseline":
        hashes = scan_folder(folder)
        with open("baseline.json", "w") as f:
            json.dump(hashes, f, indent=4)
        print("Baseline saved to baseline.json")
        print("Files:", len(hashes))

    elif command == "check":
        with open("baseline.json", "r") as f:
            baseline = json.load(f)

        current = scan_folder(folder)
        added, modified, deleted = compare(baseline, current)

        print("Added:", added)
        print("Modified:", modified)
        print("Deleted:", deleted)

    else:
        print("Unknown command:", command)

if __name__ == "__main__":
    main()