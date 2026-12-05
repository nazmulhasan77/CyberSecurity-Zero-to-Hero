# Wireshark & tcpdump Cheatsheet

## Wireshark Display Filters
```text
ip.addr == 10.10.10.5
tcp.port == 443
http.request.method == "POST"
dns.qry.name contains "example"
tcp.flags.syn == 1 && tcp.flags.ack == 0
```

## tcpdump
```bash
tcpdump -i eth0 -n host 10.10.10.5 -w capture.pcap
tcpdump -r capture.pcap -n port 80
```
