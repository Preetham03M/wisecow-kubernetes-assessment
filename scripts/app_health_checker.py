#!/usr/bin/env python3
"""Check whether a web application is up using its HTTP status code."""

import argparse
import time
import urllib.error
import urllib.request


def check(url, timeout):
    request = urllib.request.Request(url, headers={"User-Agent": "health-checker"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="Example: http://localhost:4499")
    parser.add_argument("--timeout", type=float, default=5)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--interval", type=float, default=2)
    args = parser.parse_args()

    for attempt in range(1, args.retries + 1):
        status = check(args.url, args.timeout)
        if status is not None and 200 <= status < 400:
            print(f"UP: {args.url} returned HTTP {status}")
            return 0
        print(f"Attempt {attempt}: status={status or 'no response'}")
        if attempt < args.retries:
            time.sleep(args.interval)

    print(f"DOWN: {args.url} is not responding correctly")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
