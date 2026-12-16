"""Store Monitor - starter implementation.

Checks whether websites and online stores are up and responding,
reporting HTTP status and response time. Plain Python, no external
dependencies.
"""

import argparse
import time
import urllib.error
import urllib.request

DEFAULT_URLS = ["https://www.pawzioshop.com"]


def check_url(url, timeout=10):
    """Return (ok, status_code_or_error, elapsed_ms) for a URL."""
    request = urllib.request.Request(
        url, headers={"User-Agent": "store-monitor/0.1"}
    )
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            status = response.status
    except urllib.error.HTTPError as error:
        status = error.code
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        elapsed_ms = int((time.perf_counter() - start) * 1000)
        return False, str(error), elapsed_ms
    elapsed_ms = int((time.perf_counter() - start) * 1000)
    return 200 <= status < 400, status, elapsed_ms


def main():
    parser = argparse.ArgumentParser(description="Check website/store availability.")
    parser.add_argument("urls", nargs="*", default=DEFAULT_URLS)
    parser.add_argument("--timeout", type=float, default=10)
    args = parser.parse_args()
    for url in args.urls:
        ok, status, elapsed_ms = check_url(url, timeout=args.timeout)
        label = "OK  " if ok else "DOWN"
        print(f"{label} {url} - HTTP {status} in {elapsed_ms} ms")


if __name__ == "__main__":
    main()
