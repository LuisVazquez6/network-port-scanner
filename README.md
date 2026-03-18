# Network Port Scanner

A Python-based network port scanner that identifies open ports and running services on a target host. Built to understand how network security tools work at a low level.

## Features
- Scans ports 1 through 1024
- Detects common services (SSH, HTTP, FTP, RDP, etc.)
- Multi-threaded for fast scanning
- Clean output with scan duration and summary

## Screenshot
```
==================================================
  Network Port Scanner
  Target:    45.33.32.156
  Scanning:  Ports 1 - 1024
  Started:   2026-03-18 14:52:51
==================================================

  [OPEN]  Port 22     Service: SSH

==================================================
  Scan Complete
  Open Ports Found: 1
  Ports:            [22]
  Duration:         0.573s
==================================================
```

## How to Run

**Requirements:** Python 3.x
```bash
git clone https://github.com/LuisVazquez6/network-port-scanner.git
cd network-port-scanner
python scanner.py
```

## What I Learned
- How TCP/IP connections work at the socket level
- How threading speeds up network scanning dramatically
- How to identify services running on common ports
- How real tools like Nmap work under the hood

## Disclaimer
This tool is for educational purposes only. Only scan hosts you own or have explicit permission to scan.