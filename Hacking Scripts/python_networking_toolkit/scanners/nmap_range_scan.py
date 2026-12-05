#!/usr/bin/env python3
"""Run a basic Nmap TCP connect scan against an authorized CIDR range."""
import argparse
import shutil
import subprocess

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("network", help="CIDR range, e.g. 192.168.1.0/24")
    parser.add_argument("--ports", default="22,80,443,3306",
                        help="Comma-separated ports or ranges, e.g. 22,80,443 or 1-100")
    parser.add_argument("--output", default="nmap_scan.txt")
    args = parser.parse_args()

    executable = shutil.which("nmap")
    if not executable:
        parser.error("Nmap was not found. Install Nmap and ensure it is on PATH.")

    command = [executable, "-sT", "-Pn", "-n", "-p", args.ports,
               "-oN", args.output, args.network]
    print("Running:", " ".join(command))
    print("Only scan networks for which you have authorization.")
    try:
        result = subprocess.run(command, text=True)
        print(f"\nNmap exit code: {result.returncode}")
        print(f"Report path: {args.output}")
    except OSError as exc:
        print(f"Could not start Nmap: {exc}")

if __name__ == "__main__":
    main()
