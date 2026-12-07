
import hashlib
import json
from pathlib import Path

# Project folders and baseline file
BASE_DIR = Path(__file__).resolve().parent
MONITOR_DIR = BASE_DIR / "test_files"
BASELINE_FILE = BASE_DIR / "baseline.json"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def scan_files():
    results = {}

    for file_path in MONITOR_DIR.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(MONITOR_DIR))
            results[relative_path] = calculate_hash(file_path)

    return results


def main():
    if not MONITOR_DIR.is_dir():
        print("Error: test_files folder was not found.")
        return

    current_files = scan_files()

    if not BASELINE_FILE.exists():
        with open(BASELINE_FILE, "w") as file:
            json.dump(current_files, file, indent=4)

        print("Initial baseline created successfully!")
        print(f"Monitoring {len(current_files)} file(s).")
        return

    with open(BASELINE_FILE, "r") as file:
        original_files = json.load(file)

    for filename in current_files:
        if filename not in original_files:
            print(f"[ADDED] {filename}")
        elif current_files[filename] != original_files[filename]:
            print(f"[MODIFIED] {filename}")

    for filename in original_files:
        if filename not in current_files:
            print(f"[DELETED] {filename}")

    if current_files == original_files:
        print("No file changes detected.")


if __name__ == "__main__":
    main()
