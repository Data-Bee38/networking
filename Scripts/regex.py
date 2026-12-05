import re

output = """
GigabitEthernet0/0 192.168.1.1 up
GigabitEthernet0/1 10.10.10.1 up
GigabitEthernet0/2 172.16.1.1 down
"""

ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", output)
for ip in ips:
    print(ip)

"""
192.168.1.1
10.10.10.1
172.16.1.1
"""


output = """
GigabitEthernet0/0 is up, line protocol is up
GigabitEthernet0/1 is down, line protocol is down
GigabitEthernet0/2 is up, line protocol is up
GigabitEthernet0/3 is administratively down, line protocol is down
"""

interfaces = re.findall(
    r"(\S+) is (down|administratively down)",
    output,
    re.I
)
for interface, status in interfaces:
    print(interface, ":", status)

"""
GigabitEthernet0/1 : down
GigabitEthernet0/3 : administratively down
"""


output = """
VLAN  MAC Address
10    001A.2B3C.4D5E
20    00AA.BBCC.DDEE
30    0050.7966.6800
"""

macs = re.findall(
    r"\b[0-9A-F]{4}\.[0-9A-F]{4}\.[0-9A-F]{4}\b",
    output,
    re.I
)
for mac in macs:
    print(mac)

"""
001A.2B3C.4D5E
00AA.BBCC.DDEE
0050.7966.6800
"""



output = """
Port 22: open
Port 23: closed
Port 80: open
Port 443: open
Port 3306: filtered
"""

ports = re.findall(r"Port (\d+): open", output, re.I)
print("Open ports:", ports)

"""
Open ports: ['22', '80', '443']
"""


output = """
Server: 192.168.1.1
Address: 192.168.1.1#53

Name: example.com
Address: 93.184.216.34
"""

addresses = re.findall(
    r"\b\d{1,3}(?:\.\d{1,3}){3}\b",
    output
)
print(addresses)


"""
['192.168.1.1', '192.168.1.1', '93.184.216.34']
"""