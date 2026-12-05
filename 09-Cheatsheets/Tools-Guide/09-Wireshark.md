# Wireshark — Complete Guide

- **Official Link**: https://www.wireshark.org/
- **Display Filter Reference**: https://www.wireshark.org/docs/dfref/
- **Category**: Deep Packet Inspection & Network Protocol Analyzer
- **Install**: `sudo apt install wireshark` / https://www.wireshark.org/download.html

---

## Capture vs Display Filters
- **Capture Filters (BPF syntax, set before capturing)**: `host 10.10.10.5`, `port 80`, `not port 22`
- **Display Filters (set in top filter bar after capture)**:

```text
ip.addr == 10.10.10.5                       # Source OR destination IP
ip.src == 10.10.10.5 && tcp.port == 443     # Outbound HTTPS from host
http.request.method == "POST"               # HTTP form submissions / uploads
http contains "password"                    # Search plaintext HTTP payloads
dns.qry.name contains "evil"                # Specific DNS lookups
tcp.flags.syn == 1 && tcp.flags.ack == 0    # SYN packets (detect port scans)
smb2                                        # SMB2/3 file sharing traffic
icmp                                        # Ping / ICMP tunneling checks
```

---

## Essential Investigation Techniques
1. **Follow Stream**: Right-click any packet → **Follow → TCP Stream** (or **HTTP Stream**) to read the full conversation in plain ASCII.
2. **Export Objects**: **File → Export Objects → HTTP / SMB** extracts images, scripts, or malware executables transferred over the wire.
3. **Decrypt TLS Traffic**: If you have the client's `SSLKEYLOGFILE` or server RSA private key (non-PFS), set it in *Edit → Preferences → Protocols → TLS*.
4. **CLI Companion (`tshark`)**:
   ```bash
   tshark -r capture.pcap -Y "http.request" -T fields -e ip.src -e http.host -e http.request.uri
   ```
