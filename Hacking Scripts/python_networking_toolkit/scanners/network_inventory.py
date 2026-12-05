#!/usr/bin/env python3
"""Discover hosts that reply to ping in an explicitly supplied IPv4 subnet."""
import argparse
import ipaddress
import platform
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

def ping_one(address, timeout_seconds):
    system = platform.system().lower()
    if system == "windows":
        command = ["ping", "-n", "1", "-w", str(int(timeout_seconds * 1000)), str(address)]
    else:
        command = ["ping", "-c", "1", "-W", str(max(1, int(timeout_seconds))), str(address)]
    try:
        result = subprocess.run(command, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, timeout=timeout_seconds + 2)
        return str(address) if result.returncode == 0 else None
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("network", help="IPv4 CIDR, e.g. 192.168.1.0/24")
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--timeout", type=float, default=1.0)
    args = parser.parse_args()

    try:
        network = ipaddress.ip_network(args.network, strict=False)
    except ValueError as exc:
        parser.error(str(exc))
    if network.version != 4:
        parser.error("This first version supports IPv4 only.")
    if network.num_addresses > 1024:
        parser.error("For safety and speed, limit this version to 1024 addresses.")
    if not 1 <= args.workers <= 64 or not 0.5 <= args.timeout <= 5:
        parser.error("Use 1-64 workers and a timeout between 0.5 and 5 seconds.")

    print(f"Discovering ping-responsive hosts in {network}")
    hosts = list(network.hosts())
    found = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(ping_one, ip, args.timeout) for ip in hosts]
        for future in as_completed(futures):
            result = future.result()
            if result:
                found.append(result)

    print(f"\nResponding hosts: {len(found)}")
    for host in sorted(found, key=ipaddress.ip_address):
        print(host)
    print("\nNote: devices that block ICMP may be online but will not appear.")

if __name__ == "__main__":
    main()
