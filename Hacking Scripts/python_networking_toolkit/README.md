# Python Networking Toolkit

A progressive, cross-platform collection of individual Python networking scripts for Windows 11 and Ubuntu/Linux.

## Safety and scope

Use these tools only on systems and networks you own or are explicitly authorized to test. Start with your own computer, a home lab, or a Cisco CML/GNS3 topology.

The original file-scanner and FTP wordlist scripts are retained as reference material only. The toolkit does **not** include file encryption or password guessing. The replacement file inventory is read-only and asks for a directory; the FTP replacement tests one credential supplied by the operator.

## Requirements

- Python 3.10 or newer
- No third-party packages are needed for the Phase 1 scripts.
- `nmap` is optional and must be installed separately to use `scanners/nmap_range_scan.py`.

Check Python:

```bash
python --version
```

On some Linux installations use `python3` instead of `python`.

## Run scripts

Run commands from the project folder. Examples:

```bash
python diagnostics/ip_calculator.py
python diagnostics/ping_test.py 192.168.1.1
python scanners/tcp_port_scanner.py 192.168.1.1
python scanners/banner_grabber.py 192.168.1.1
python servers/tcp_echo_server.py
python scanners/network_inventory.py 192.168.1.0/24
python scanners/mysql_service_check.py 192.168.1.10
python scanners/ftp_connection_test.py 192.168.1.10
python utilities/file_extension_inventory.py
python scanners/nmap_range_scan.py 192.168.1.0/24
```

On Linux, if `python` is not mapped to Python 3, substitute `python3`.

## Toolkit contents

| Script | Purpose |
|---|---|
| `diagnostics/ip_calculator.py` | IPv4/IPv6 network and subnet calculations |
| `diagnostics/ping_test.py` | Cross-platform ping test |
| `scanners/tcp_port_scanner.py` | Small, configurable TCP port scan |
| `scanners/banner_grabber.py` | Read a service banner from a TCP port |
| `scanners/network_inventory.py` | Discover responding hosts in a specified subnet |
| `scanners/mysql_service_check.py` | Check whether TCP/3306 is reachable |
| `scanners/ftp_connection_test.py` | Test one authorized FTP login |
| `scanners/nmap_range_scan.py` | Run Nmap against an explicitly supplied CIDR |
| `servers/tcp_echo_server.py` | Multi-client TCP echo server for lab practice |
| `utilities/file_extension_inventory.py` | Read-only file inventory in a chosen folder |

## Learning path

1. IP addressing and subnetting
2. Ping, DNS, and TCP connectivity
3. Port scanning and banner grabbing
4. Client/server sockets
5. Network inventory and Nmap
6. Cisco SSH automation with Netmiko (next phase)

## Platform notes

- `ping_test.py` chooses the Windows or Unix ping flags automatically.
- `network_inventory.py` uses the system ping command. Host discovery can be blocked by firewalls even when a device is online.
- `nmap_range_scan.py` requires the Nmap executable to be installed and available on PATH.
- The echo server listens on `127.0.0.1` by default, so it is not exposed to the LAN unless you deliberately change the bind address.
