# How The Web Works

## 1. DNS (Domain Name System)
Translates human-readable domain names (`example.com`) into IP addresses (`93.184.216.34`).
- **Record Types**: `A` (IPv4), `AAAA` (IPv6), `CNAME` (alias), `MX` (mail), `TXT` (verification/SPF).
- **Hierarchy**: Root Server → TLD Server (`.com`) → Authoritative Nameserver.

## 2. HTTP & HTTPS
- **Methods**: `GET` (retrieve), `POST` (submit), `PUT` (update), `DELETE` (remove).
- **Status Codes**:
  - `2xx` Success (`200 OK`)
  - `3xx` Redirect (`301/302`)
  - `4xx` Client Error (`400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`)
  - `5xx` Server Error (`500 Internal Server Error`)
- **HTTPS**: HTTP encrypted over **TLS**.

## 3. How Websites Work
- **Frontend**: HTML (structure), CSS (styling), JavaScript (interactivity).
- **Backend**: Server-side code (Python, Node.js, PHP, Go) + Database (PostgreSQL, MySQL).
