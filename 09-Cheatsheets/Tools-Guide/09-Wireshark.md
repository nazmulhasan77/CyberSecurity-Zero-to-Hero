# Wireshark

- **Official Link**: https://www.wireshark.org/
- **Category**: Network Protocol Analyzer (Packet Capture & Inspection)
- **Install**: `sudo apt install wireshark` / https://www.wireshark.org/download.html

## Essential Display Filters
```text
ip.addr == 10.10.10.5                  # Traffic to or from IP
ip.src == 10.10.10.5                   # Source IP only
tcp.port == 80 || tcp.port == 443      # HTTP or HTTPS
http.request.method == "POST"          # HTTP POST requests
dns.qry.name contains "example"        # DNS queries containing string
tcp.flags.syn == 1 && tcp.flags.ack == 0  # TCP SYN packets (port scan detection)
icmp                                   # Ping / ICMP traffic
```

## Key Workflows
- **Follow TCP/HTTP Stream**: Right-click packet → *Follow* → *TCP Stream* (reconstructs full conversation).
- **Export Objects**: *File* → *Export Objects* → *HTTP* (extracts downloaded files from `.pcap`).
- **Statistics**: *Statistics* → *Conversations* / *Protocol Hierarchy* (spot top talkers and anomalies).
