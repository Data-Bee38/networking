#!/usr/bin/env python3
"""Connect to one authorized TCP service and attempt to read its greeting."""
import argparse
import socket

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Hostname or IP address")
    parser.add_argument("port", type=int, help="TCP port")
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()

    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535.")

    try:
        with socket.create_connection((args.target, args.port), timeout=args.timeout) as sock:
            sock.settimeout(args.timeout)
            try:
                data = sock.recv(1024)
            except socket.timeout:
                data = b""
            if data:
                print(data.decode("utf-8", errors="replace").strip())
            else:
                print("Connected, but the service did not send an immediate banner.")
    except OSError as exc:
        print(f"Connection failed: {exc}")

if __name__ == "__main__":
    main()
