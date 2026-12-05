"""Educational TCP Banner Grabber for service fingerprinting."""

import argparse
import socket


def grab_banner(host: str, port: int, timeout: float) -> str:
    """Connect to host:port, send a minimal probe if needed, and return the banner."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        sock.connect((host, port))
        try:
            data = sock.recv(1024)
            if not data:
                sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                data = sock.recv(1024)
            return data.decode("utf-8", errors="replace").strip()
        except socket.timeout:
            return "<no banner received (timeout)>"


def main() -> None:
    parser = argparse.ArgumentParser(description="Educational TCP Banner Grabber")
    parser.add_argument("host", help="Target IP or hostname")
    parser.add_argument("-p", "--ports", nargs="+", type=int, default=[21, 22, 25, 80, 443], help="Ports to probe")
    parser.add_argument("-t", "--timeout", type=float, default=2.0, help="Socket timeout (s)")
    args = parser.parse_args()

    for port in args.ports:
        try:
            banner = grab_banner(args.host, port, args.timeout)
            print(f"[{args.host}:{port}] {banner.splitlines()[0] if banner else '<empty>'}")
        except Exception as e:
            print(f"[{args.host}:{port}] Error: {e}")


if __name__ == "__main__":
    main()
