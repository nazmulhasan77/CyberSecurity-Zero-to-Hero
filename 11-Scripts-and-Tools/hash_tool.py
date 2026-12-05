"""Educational Hash Utility for computing cryptographic digests of strings or files."""

import argparse
import hashlib
from pathlib import Path


def hash_bytes(data: bytes, algorithm: str) -> str:
    """Return hex digest of bytes using the specified hashlib algorithm."""
    h = hashlib.new(algorithm)
    h.update(data)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute cryptographic hashes")
    parser.add_argument("target", help="String to hash, or file path if --file is set")
    parser.add_argument("-a", "--algo", default="sha256", choices=["md5", "sha1", "sha256", "sha512"])
    parser.add_argument("-f", "--file", action="store_true", help="Treat target as a file path")
    args = parser.parse_args()

    data = Path(args.target).read_bytes() if args.file else args.target.encode("utf-8")
    print(f"{args.algo.upper()}: {hash_bytes(data, args.algo)}")


if __name__ == "__main__":
    main()
