#!/usr/bin/env python3
"""Test one FTP credential on a server you administer or are authorized to test."""
from ftplib import FTP, error_perm
import argparse
import getpass

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("server", help="FTP server hostname or IP")
    parser.add_argument("--port", type=int, default=21)
    args = parser.parse_args()

    username = input("FTP username: ").strip()
    password = getpass.getpass("FTP password: ")

    try:
        with FTP() as ftp:
            ftp.connect(args.server, args.port, timeout=5)
            ftp.login(username, password)
            print(f"Login successful. Server welcome: {ftp.getwelcome()}")
            ftp.quit()
    except (OSError, error_perm) as exc:
        print(f"FTP connection/login failed: {exc}")

if __name__ == "__main__":
    main()
