#!/usr/bin/env python3
"""Scan a small, explicitly selected list/range of TCP ports on one authorized host."""
import argparse
import socket

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]

def parse_ports(value):
    ports = set()
    for item in value.split(","):
        item = item.strip()
        if not item:
            continue
        if "-" in item:
            start, end = map(int, item.split("-", 1))
            if start > end:
                raise argparse.ArgumentTypeError("Range start must be <= range end.")
            ports.update(range(start, end + 1))
        else:
            ports.add(int(item))
    if not ports or min(ports) < 1 or max(ports) > 65535:
        raise argparse.ArgumentTypeError("Ports must be between 1 and 65535.")
    if len(ports) > 256:
        raise argparse.ArgumentTypeError("Limit each run to 256 ports.")
    return sorted(ports)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="Hostname or IP address you are authorized to test")
    parser.add_argument("--ports", default=",".join(map(str, COMMON_PORTS)),
                        help="Comma-separated ports/ranges, e.g. 22,80,443 or 1-100")
    parser.add_argument("--timeout", type=float, default=0.8, help="Seconds per connection (default: 0.8)")
    args = parser.parse_args()
    try:
        ports = parse_ports(args.ports)
        address = socket.gethostbyname(args.target)
    except (ValueError, socket.gaierror, argparse.ArgumentTypeError) as exc:
        parser.error(str(exc))
    if not 0.1 <= args.timeout <= 5:
        parser.error("--timeout must be between 0.1 and 5 seconds")

    print(f"Target: {args.target} ({address})")
    print(f"Checking {len(ports)} TCP ports...\n")
    for port in ports:
        try:
            with socket.create_connection((address, port), timeout=args.timeout):
                print(f"OPEN  TCP/{port}")
        except (ConnectionRefusedError, TimeoutError, OSError):
            pass
    print("\nScan complete. A filtered or blocked port may not respond.")

if __name__ == "__main__":
    main()
