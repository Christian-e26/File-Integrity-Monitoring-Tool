# File Integrity Monitoring Tool

## Project Overview

This project was developed for CIS4365 at the University of North Florida. It is a Python-based security tool that uses SHA-256 cryptographic hashing to detect changes to files within a monitored directory.

## Features

- Creates an initial baseline of monitored files.
- Detects newly added files.
- Detects modifications to existing files.
- Detects deleted files.
- Supports files within subdirectories.
- Displays detection results in the terminal.

## Requirements

- Python 3
- Windows, macOS, or Linux

No additional Python packages are required.

## Installation and Setup

1. Download or clone this repository.
2. Extract the ZIP file if downloaded.
3. Open a terminal in the project directory.
4. Make sure the test_files folder is present.

## Running the Program

Run the following command:

```bash
python monitor.py
```

If your system uses python3 instead, run:

```bash
python3 monitor.py
```

On the first run, the program scans the test_files directory and creates a baseline.json file containing the SHA-256 hashes of the monitored files.

On subsequent runs, the program compares the current files against the saved baseline.

## Testing the Program

### Baseline Test

Run the program twice without changing any files. The second run should report:

No file changes detected.

### Added File Test

Create a new text file inside the test_files directory and run the program again.

Expected output: [ADDED] filename

### Modified File Test

Edit a file that existed when the original baseline was created. Save the file and run the program again.

Expected output: [MODIFIED] filename

### Deleted File Test

Delete a file that existed when the original baseline was created and run the program again.

Expected output: [DELETED] filename

## Resetting the Baseline

To create a new baseline, restore the monitored directory to a known, trusted state, remove or back up baseline.json, and run monitor.py again.

The program does not automatically update the original baseline after detecting changes.

## Technologies Used

- Python
- SHA-256
- hashlib
- json
- pathlib

## Limitations

- The program scans files only when manually executed.
- It does not provide continuous monitoring.
- It does not prevent or reverse file changes.
- It cannot identify who modified a file.
- The baseline must be protected against unauthorized changes.

## Future Improvements

- Automated scheduled scans
- Persistent event logging
- Real-time notifications
- Improved error handling
- Secure baseline management

## Author

Christian Estes

University of North Florida

CIS4365 - Individual Security Project

Fall 2026
