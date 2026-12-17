import requests
from urllib.parse import urlparse
import os
from concurrent.futures import ThreadPoolExecutor,as_completed
from scanner import load_wordlist, count_wordlist
print(r"""
████  █████  ████  █   █   ███   █   █  █   █
█   █   █    █   █ █   █  █   █  █   █  █  █
█   █   █    ████  █████  █████  █ █ █  ███
█   █   █    █ █   █   █  █   █  ██ ██  █  █
████  █████  █  ██ █   █  █   █  █   █  █   █

             DIRECTORY ENUMERATION TOOL
                       v1.0
""")

Target = input("Enter url: ").strip()
parsed = urlparse(Target)

if parsed.scheme in ("https", "http") and len(parsed.netloc) != 0:
    print(f"Target: {Target}")
else:
    print("Invalid URL")
    exit()

successful = []
redirects = []
tested = 0

wordpath, total = count_wordlist()
directories = load_wordlist(wordpath)
def scan_directory(directory):
    url = Target.rstrip("/") + "/" + directory

    try:
        response = requests.get(url, timeout=10,allow_redirects=False)
        return url, response.status_code, response.headers.get("Location")
    except requests.exceptions.Timeout:
        return url, None, None


    except requests.exceptions.RequestException:
        return url, None, None
   
with ThreadPoolExecutor(max_workers=10) as executor:

    futures = {
        executor.submit(scan_directory, directory): directory
        for directory in directories
    }

    for future in as_completed(futures):
        directory = futures[future]
        url, status, redirect = future.result()

        tested += 1

        if status == 200:
            successful.append(url)

        elif status in (301, 302, 307, 308):
            redirects.append((url, redirect))

    

        os.system("clear")

        print("========== DIRHAWK ==========")
        print(f"Target: {Target}")
        print(f"Progress: {tested}/{total}")

        print("\nSUCCESSFUL:")
        for item in successful:
            print(f"[200] {item}")

        print("\nREDIRECTS:")
        for item in redirects:
            print(f"[REDIRECT] {item[0]} -> {item[1]}")

        print(f"\nCurrently scanning: {directory}")

print("\n========== SCAN SUMMARY ==========")
print(f"Directories tested: {tested}")
print(f"Successful: {len(successful)}")
print(f"Redirects: {len(redirects)}")
