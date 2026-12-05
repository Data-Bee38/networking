#!/usr/bin/env python3
"""Calculate network details for an IPv4 or IPv6 address/CIDR."""
import ipaddress

def main():
    value = input("Enter an IP address with prefix (example 192.168.1.10/24): ").strip()
    try:
        interface = ipaddress.ip_interface(value)
        network = interface.network
    except ValueError as exc:
        print(f"Invalid address: {exc}")
        return

    print("\n--- Address information ---")
    print(f"IP address : {interface.ip}")
    print(f"IP version : IPv{interface.version}")
    print(f"Prefix     : /{network.prefixlen}")
    print(f"Netmask    : {getattr(network, 'netmask', 'Not applicable')}")
    print(f"Network    : {network.network_address}")
    print(f"Broadcast  : {getattr(network, 'broadcast_address', 'Not applicable')}")
    print(f"Total IPs  : {network.num_addresses}")

    if interface.version == 4 and network.prefixlen <= 30:
        print(f"First host : {network.network_address + 1}")
        print(f"Last host  : {network.broadcast_address - 1}")
    elif interface.version == 4:
        print("Usable host range: /31 and /32 have special point-to-point/host semantics.")

    print(f"Private    : {interface.ip.is_private}")
    print(f"Multicast  : {interface.ip.is_multicast}")

if __name__ == "__main__":
    main()
