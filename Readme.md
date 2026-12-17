# 🦅 DirHawk

**DirHawk** is a lightweight, multithreaded directory enumeration tool built with Python. It scans web applications for accessible directories and endpoints using a user-provided wordlist.

Developed as a hands-on Python project to strengthen programming skills while exploring web reconnaissance and offensive security concepts.

## Features

- **ASCII Banner:** Displays the DirHawk banner when the tool launches and during dashboard refreshes.
- **Directory Enumeration:** Uses custom wordlists to discover accessible directories.
- **Multithreading:** Uses Python's `ThreadPoolExecutor` to execute multiple HTTP requests concurrently.
- **Concurrent Workers:** Supports 10 simultaneous worker threads by default.
- **Live Progress Dashboard:** Displays scan progress and discovered results in the terminal.
- **HTTP Status Detection:**
  - `200` – Successful response.
  - `301` – Moved Permanently.
  - `302` – Found.
  - `307` – Temporary Redirect.
  - `308` – Permanent Redirect.
- **Redirect Detection:** Captures the `Location` response header.
- **Timeout Handling:** Uses a 10-second request timeout to prevent requests from hanging indefinitely.
- **Custom Wordlists:** Supports user-provided wordlists, including SecLists.
- **Scan Summary:** Displays the total number of tested directories, successful responses, and redirects.

## Requirements

- Python 3
- Requests library
- Linux terminal (recommended)

## Installation

Clone the repository:

```bash
git clone https://github.com/UNDEDLUFFY/DirHawk.git
```

Navigate into the project directory:

```bash
cd DirHawk
```

Install the dependency:

```bash
python3 -m pip install requests
```

If your Linux distribution uses externally managed Python environments, create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install requests
```

## Usage

Start DirHawk:

```bash
python3 main.py
```

Enter your target URL:

```text
Enter url: https://example.com
```

Provide the path to your wordlist:

```text
Enter wordlist: /path/to/wordlist.txt
```

DirHawk will begin scanning and display discovered directories through its live terminal dashboard.

## Example Output

```text
████  █████  ████  █   █   ███   █   █  █   █
█   █   █    █   █ █   █  █   █  █   █  █  █
█   █   █    ████  █████  █████  █ █ █  ███
█   █   █    █ █   █   █  █   █  ██ ██  █  █
████  █████  █  ██ █   █  █   █  █   █  █   █

             DIRECTORY ENUMERATION TOOL
                       v1.0

Target: https://example.com
Progress: 45/1000

SUCCESSFUL:
[200] https://example.com/admin
[200] https://example.com/login

REDIRECTS:
[REDIRECT] https://example.com/dashboard -> /login

Currently scanning: uploads
```

## Scan Summary

After scanning is complete, DirHawk displays a summary:

```text
========== SCAN SUMMARY ==========
Directories tested: 1000
Successful: 2
Redirects: 1
```

## Project Structure

```text
DirHawk/
│
├── main.py
├── scanner.py
└── README.md
```

| File | Description |
|---|---|
| `main.py` | Handles URL validation, HTTP requests, multithreading, result processing, and terminal dashboard. |
| `scanner.py` | Handles wordlist loading and counting. |
| `README.md` | Project documentation. |

## Technologies Used

- Python
- Requests
- urllib.parse
- concurrent.futures
- Linux

## Learning Objectives

Building DirHawk provided practical experience with:

- Python modular programming and imports.
- HTTP requests and response handling.
- URL parsing and validation.
- Exception handling.
- File handling and wordlist processing.
- Multithreading with `ThreadPoolExecutor`.
- Asynchronous task completion using `as_completed`.
- Managing concurrent HTTP requests.
- Building terminal-based interfaces.

## Future Improvements

- Configurable thread count.
- Additional HTTP status-code classification.
- Exporting scan results to files.
- Improved error reporting.
- Connection pooling.
- More advanced terminal output.

## Disclaimer

DirHawk is intended for educational purposes and authorized security testing only.

Only scan websites, servers, and applications that you own or have explicit permission to test. Unauthorized directory enumeration may violate applicable laws or terms of service.

---

**Developed by UNDEDLUFFY**
