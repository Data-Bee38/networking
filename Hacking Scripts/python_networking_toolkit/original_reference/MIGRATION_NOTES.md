# Original scripts: preservation and migration notes

The uploaded `scripts.py` is preserved in this folder as `scripts_original_mixed.txt`.

| Original exercise | Toolkit replacement |
|---|---|
| Scan all of `/` for `.txt` files | `utilities/file_extension_inventory.py` — read-only, chosen directory, CSV report |
| FTP password-list loop | `scanners/ftp_connection_test.py` — one operator-supplied credential; no password guessing |
| Multiport banner grabber | `scanners/banner_grabber.py` plus `scanners/tcp_port_scanner.py` |
| TCP echo server | `servers/tcp_echo_server.py` — context managers, `sendall`, multiple clients, clean shutdown |
| Bash Nmap range scan | `scanners/nmap_range_scan.py` — Python `subprocess` argument list |
| Bash MySQL scan | `scanners/mysql_service_check.py` — Python socket connectivity test |

The original file scanner's root-wide traversal is intentionally not reproduced: scanning the entire filesystem is noisy, slow, and can hit protected/system paths. The replacement is read-only and scoped to a folder chosen by the operator.

The FTP wordlist script attempts repeated password guesses. It is not included as an executable feature. The replacement tests one authorized credential and does not automate guessing.
