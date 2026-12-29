# Networking fundamentals — quick study notes

## 1. IP address
An IP address identifies a device/interface on an IP network so data can be routed to it. IPv4 looks like 192.168.1.10; IPv6 uses longer hexadecimal groups. Private addresses are used inside local networks; public addresses are internet-routable.

- Linux address: ip addr
- Linux routes/default gateway: ip route
- Windows address: ipconfig

## 2. DNS
DNS (Domain Name System) translates domain names such as example.com into IP address records. If DNS fails, a site may be unreachable by name even when its IP is reachable.

- Query DNS: nslookup example.com
- Linux alternative: dig example.com (install dnsutils if needed)

## 3. DHCP
DHCP (Dynamic Host Configuration Protocol) automatically leases network settings, commonly an IP address, subnet mask/prefix, default gateway and DNS servers.

## 4. TCP vs UDP
- TCP is connection-oriented and provides ordered, reliable delivery with retransmission. Common uses include HTTPS and SSH.
- UDP sends datagrams without TCP's delivery/order guarantees. It is used where low overhead or application-managed delivery is useful, including DNS queries and real-time media.

## 5. Ports
A port identifies an application/service endpoint on a host. IP address + transport protocol + port help identify where traffic should go.

- 22 — SSH
- 53 — DNS
- 80 — HTTP
- 443 — HTTPS
- 8000 — Django development server default in this lab

An open port does not automatically mean the application is healthy.

## 6. Connectivity commands
- Linux/macOS: ping -c 4 example.com
- Windows: ping example.com
- Windows route tracing: tracert example.com
- Linux route tracing: traceroute example.com (may need installation) or tracepath example.com
- Listening TCP ports: ss -ltn
- Test a web endpoint: curl -I https://example.com

Some networks block ICMP, so a failed ping alone does not prove a website is down. Use more than one test.

## 7. Simple troubleshooting order
1. Check Wi-Fi/Ethernet connection.
2. Check IP address and default route (ip addr, ip route).
3. Test the gateway IP with ping.
4. Test a known external IP if permitted.
5. Test DNS with nslookup.
6. Test the service/port with curl or ss.
7. Record the exact error, time, scope and recent changes.

## Quick self-check
1. What does DNS do?
2. Which protocol provides ordered, reliable delivery: TCP or UDP?
3. What is DHCP used for?
4. What does port 443 commonly serve?
5. Why is a failed ping not conclusive proof that a web service is down?

Write your answers in your own words before looking them up.
