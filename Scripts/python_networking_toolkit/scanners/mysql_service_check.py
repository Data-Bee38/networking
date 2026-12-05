#!/usr/bin/env python3
"""Check whether a MySQL/MariaDB TCP listener is reachable on an authorized host."""
import argparse
import socket

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Hostname or IP address")
    parser.add_argument("--port", type=int, default=3306)
    parser.add_argument("--timeout", type=float, default=2.0)
    args = parser.parse_args()

    try:
        with socket.create_connection((args.target, args.port), timeout=args.timeout):
            print(f"TCP/{args.port} is reachable on {args.target}.")
            print("This confirms TCP connectivity, not successful database authentication.")
    except OSError as exc:
        print(f"TCP/{args.port} is not reachable: {exc}")

if __name__ == "__main__":
    main()
