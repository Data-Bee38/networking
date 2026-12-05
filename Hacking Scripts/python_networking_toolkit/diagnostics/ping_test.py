#!/usr/bin/env python3
"""Cross-platform ping test for one host."""
import platform
import subprocess
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python ping_test.py <hostname-or-IP>")
        raise SystemExit(2)

    target = sys.argv[1]
    count_flag = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", count_flag, "4", target]
    print(f"Running: {' '.join(command)}\n")

    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=15)
        print(result.stdout or result.stderr)
        print("Result:", "reachable (ping replies received)" if result.returncode == 0 else "no successful ping reply")
    except FileNotFoundError:
        print("The ping command was not found on this system.")
    except subprocess.TimeoutExpired:
        print("Ping timed out.")

if __name__ == "__main__":
    main()
