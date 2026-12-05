"""Educational HTTP Directory Fuzzer using Python's standard library."""

import argparse
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def check_path(base_url: str, word: str, timeout: float) -> tuple[str, int] | None:
    """Send a GET request to base_url/word and return (url, status) if interesting."""
    url = f"{base_url.rstrip('/')}/{word.lstrip('/')}"
    req = urllib.request.Request(url, headers={"User-Agent": "EduFuzzer/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return (url, resp.status)
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 401, 403):
            return (url, e.code)
    except Exception:
        pass
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Educational HTTP Directory Fuzzer")
    parser.add_argument("url", help="Target base URL (e.g. http://127.0.0.1:8000)")
    parser.add_argument("-w", "--wordlist", required=True, help="Path to wordlist file")
    parser.add_argument("-t", "--timeout", type=float, default=2.0, help="Request timeout (s)")
    parser.add_argument("--workers", type=int, default=20, help="Concurrent threads")
    args = parser.parse_args()

    words = [line.strip() for line in Path(args.wordlist).read_text(encoding="utf-8", errors="ignore").splitlines() if line.strip()]
    print(f"Fuzzing {args.url} with {len(words)} words...")

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        for res in executor.map(lambda w: check_path(args.url, w, args.timeout), words):
            if res:
                print(f"[{res[1]}] {res[0]}")


if __name__ == "__main__":
    main()
