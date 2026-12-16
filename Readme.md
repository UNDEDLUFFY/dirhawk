
# DirHawk

**DirHawk** is a lightweight, multithreaded directory enumeration tool built with Python. It scans web applications for accessible directories and endpoints using a user-provided wordlist.

The project was developed to strengthen my practical Python skills while exploring web reconnaissance and offensive security concepts.

## Features

- **Directory Enumeration:** Uses a custom wordlist to discover accessible directories.
- **Multithreading:** Uses Python's `ThreadPoolExecutor` to perform multiple HTTP requests concurrently.
- **Live Progress Dashboard:** Displays scan progress and discovered results in the terminal.
- **HTTP Status Detection:**
  - `200` – Successful response.
  - `301`, `302`, `307`, `308` – Redirect responses.
- **Redirect Detection:** Captures the `Location` header for redirect responses.
- **Request Timeout:** Uses a timeout to prevent requests from hanging indefinitely.
- **Custom Wordlists:** Supports user-provided wordlists, including SecLists.

## Requirements

- Python 3
- `requests` library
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

Install the required dependency:

```bash
python3 -m pip install requests
```

If your Linux distribution uses externally managed Python environments, consider using a virtual environment.

## Usage

Run the program:

```bash
python3 main.py
```

The tool will prompt you for the target URL:

```text
Enter url: https://example.com
```

Next, provide the path to your wordlist:

```text
Enter wordlist: /path/to/wordlist.txt
```

DirHawk will begin scanning the target and display its progress and discovered directories.

## Example Output

```text
========== DIRHAWK ==========
Target: https://example.com
Progress: 45/1000

SUCCESSFUL:
[200] https://example.com/admin
[200] https://example.com/login

REDIRECTS:
[REDIRECT] https://example.com/dashboard -> /login

Recently completed: uploads
```

## Project Structure

```text
DirHawk/
│
├── main.py
├── scanner.py
└── README.md
```

- `main.py` – Handles target validation, HTTP requests, multithreading, result processing, and terminal output.
- `scanner.py` – Handles wordlist loading and counting.

## Technologies Used

- Python
- Requests
- urllib.parse
- concurrent.futures
- Linux

## Learning Objectives

This project helped me practise:

- Python modular programming and imports.
- Working with HTTP requests and responses.
- URL parsing and validation.
- Exception handling.
- File handling and wordlist processing.
- Multithreading with `ThreadPoolExecutor`.
- Processing asynchronous task completion with `as_completed`.
- Building a terminal-based scanning interface.

## Disclaimer

DirHawk is intended for educational purposes and authorized security testing only.

Only scan websites, servers, and applications that you own or have explicit permission to test. Unauthorized directory enumeration may violate applicable laws or terms of service.

## Future Improvements

- Additional HTTP status-code classification.
- Configurable thread count.
- Export scan results to a file.
- Improved error reporting.
- Connection pooling for more efficient HTTP requests.
