C:\Users\saijayakrishna>ipconfig

Windows IP Configuration


Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : mshome.net
   Link-local IPv6 Address . . . . . : fe80::9411:5c25:f0fa:720f%8
   IPv4 Address. . . . . . . . . . . : 192.168.137.239
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.137.1

C:\Users\saijayakrishna>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : HP
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : 98-5F-41-A8-A2-BF
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : 9A-5F-41-A8-A2-BE
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : mshome.net
   Description . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address. . . . . . . . . : 98-5F-41-A8-A2-BE
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::9411:5c25:f0fa:720f%8(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.137.239(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . : 30 December 2026 15:02:04
   Lease Expires . . . . . . . . . . : 06 January 2027 15:02:04
   Default Gateway . . . . . . . . . : 192.168.137.1
   DHCP Server . . . . . . . . . . . : 192.168.137.1
   DHCPv6 IAID . . . . . . . . . . . : 194535233
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-A2-D0-1A-98-5F-41-A8-A2-BE
   DNS Servers . . . . . . . . . . . : 192.168.137.1
   NetBIOS over Tcpip. . . . . . . . : Enabled

C:\Users\saijayakrishna>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\saijayakrishna> ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),

C:\Users\saijayakrishna>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=26ms TTL=115
Reply from 8.8.8.8: bytes=32 time=20ms TTL=115
Reply from 8.8.8.8: bytes=32 time=21ms TTL=115
Reply from 8.8.8.8: bytes=32 time=284ms TTL=115

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 20ms, Maximum = 284ms, Average = 87ms

C:\Users\saijayakrishna>nslookup google.com
Server:  Nithin-laptop.mshome.net
Address:  192.168.137.1

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4000:1006::65
          2404:6800:4000:1006::71
          2404:6800:4000:1006::8a
          2404:6800:4000:1006::66
          142.250.207.142


C:\Users\saijayakrishna>tracert google.com

Tracing route to google.com [142.250.207.142]
over a maximum of 30 hops:

  1     5 ms     *        3 ms  Nithin-laptop.mshome.net [192.168.137.1]
  2  Nithin-laptop.mshome.net [192.168.137.1]  reports: Destination net unreachable.

Trace complete.

C:\Users\saijayakrishna>getmac

Physical Address    Transport Name
=================== ==========================================================
98-5F-41-A8-A2-BE   \Device\Tcpip_{63839403-4F63-4024-B449-7377B4D4D36B}
