# 11 - Scripts and Tools

Educational Python scripts (standard library only — no `pip install` required) for learning how security tools work under the hood.

## Scripts
- [port_scanner.py](./port_scanner.py) — Multi-threaded TCP port scanner.
  ```bash
  python port_scanner.py 127.0.0.1 -s 1 -e 1024
  ```
- [hash_tool.py](./hash_tool.py) — Compute SHA-256 / MD5 / SHA-1 / SHA-512 hashes for strings or files.
  ```bash
  python hash_tool.py "hello" -a sha256
  ```
- [dir_fuzzer.py](./dir_fuzzer.py) — Multi-threaded HTTP directory fuzzer.
  ```bash
  python dir_fuzzer.py http://127.0.0.1:8000 -w wordlist.txt
  ```
- [banner_grabber.py](./banner_grabber.py) — TCP service banner grabber.
  ```bash
  python banner_grabber.py 127.0.0.1 -p 22 80 443
  ```
- [log_analyzer.py](./log_analyzer.py) — Security log analyzer for failed logins and top source IPs.
  ```bash
  python log_analyzer.py samples/sample_auth.log -n 10
  ```
- [cyber_quiz.py](./cyber_quiz.py) — Interactive terminal quiz for Ports, OSI layers, Windows Event IDs, and Nmap.
  ```bash
  python cyber_quiz.py -n 5
  ```

## Sample Data ([samples/](./samples/))
- `samples/sample_auth.log` — Practice log file for `log_analyzer.py`.
- `samples/sample_wordlist.txt` — Small wordlist for testing `dir_fuzzer.py`.
