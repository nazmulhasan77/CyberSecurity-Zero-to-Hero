"""Educational Security Log Analyzer for auth/web logs."""

import argparse
import re
from collections import Counter
from pathlib import Path

IP_REGEX = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
FAILED_KEYWORDS = ("failed password", "authentication failure", "invalid user", "401 ", "403 ")


def analyze_log(log_path: Path, top_n: int) -> None:
    """Scan a log file for failed auth/error patterns and summarize top source IPs."""
    ip_counts: Counter[str] = Counter()
    suspicious_lines = 0
    total_lines = 0

    with log_path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            total_lines += 1
            lower = line.lower()
            if any(k in lower for k in FAILED_KEYWORDS):
                suspicious_lines += 1
                for ip in IP_REGEX.findall(line):
                    ip_counts[ip] += 1

    print(f"Analyzed {total_lines} lines in {log_path}")
    print(f"Suspicious / failed-auth lines: {suspicious_lines}")
    if ip_counts:
        print(f"\nTop {top_n} Source IPs:")
        for ip, count in ip_counts.most_common(top_n):
            print(f"  {ip:<16} {count} hits")


def main() -> None:
    parser = argparse.ArgumentParser(description="Educational Security Log Analyzer")
    parser.add_argument("logfile", help="Path to auth.log, access.log, etc.")
    parser.add_argument("-n", "--top", type=int, default=10, help="Number of top IPs to display")
    args = parser.parse_args()
    analyze_log(Path(args.logfile), args.top)


if __name__ == "__main__":
    main()
