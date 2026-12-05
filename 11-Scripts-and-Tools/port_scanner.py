"""Educational TCP Port Scanner using Python's socket and concurrent.futures."""

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def scan_port(host: str, port: int, timeout: float) -> int | None:
    """Attempt a TCP connection to host:port; return port if open, else None."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        if sock.connect_ex((host, port)) == 0:
            return port
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Educational TCP Port Scanner")
    parser.add_argument("host", help="Target IP or hostname (authorized targets only)")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--timeout", type=float, default=0.5, help="Socket timeout in seconds")
    parser.add_argument("-w", "--workers", type=int, default=100, help="Max concurrent threads")
    args = parser.parse_args()

    print(f"Scanning {args.host} ports {args.start}-{args.end}...")
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        results = executor.map(lambda p: scan_port(args.host, p, args.timeout), range(args.start, args.end + 1))

    open_ports = [p for p in results if p is not None]
    if open_ports:
        print("Open ports:", ", ".join(map(str, open_ports)))
    else:
        print("No open ports found in the specified range.")


if __name__ == "__main__":
    main()
