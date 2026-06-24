# Network & Port Scanner

## Overview

Network & Port Scanner is a Python-based cybersecurity project that discovers active hosts and scans common TCP ports on a target system. The project helps students understand computer networks, socket programming, port scanning concepts, and basic security assessment techniques.

---

## Features

* Scan a target IP address
* Detect open and closed ports
* Display scan results in real time
* Identify common network services
* Generate scan reports
* Easy-to-use command line interface
* Built using Python Socket Programming

---

## Technologies Used

* Python 3.x
* Socket Module
* VS Code
* Windows Command Prompt / PowerShell

---

## Project Structure

```text
NetworkScanner/
│
├── scanner.py
├── ping_sweep.py
├── port_scanner.py
├── service_detector.py
├── report.py
├── requirements.txt
└── README.md
```

---

## System Architecture

```text
+------------------+
|      User        |
+--------+---------+
         |
         v
+------------------+
|   scanner.py     |
+--------+---------+
         |
         v
+------------------+
| Port Scan Module |
+--------+---------+
         |
         v
+------------------+
| Socket Connection|
+--------+---------+
         |
         v
+------------------+
| Target Device/IP |
+--------+---------+
         |
         v
+------------------+
| Scan Results     |
+------------------+
```

---

## Workflow Diagram

```text
+----------------+
| Start Program  |
+-------+--------+
        |
        v
+----------------+
| Enter Target IP|
+-------+--------+
        |
        v
+----------------+
| Scan Ports     |
+-------+--------+
        |
        v
+----------------+
| Check Status   |
+-------+--------+
        |
        v
+----------------+
| Open/Closed?   |
+-------+--------+
        |
        v
+----------------+
| Display Result |
+-------+--------+
        |
        v
+----------------+
| Scan Complete  |
+----------------+
```

---

## Installation

### Step 1

Install Python:

```bash
python --version
```

### Step 2

Install Required Libraries:

```bash
pip install -r requirements.txt
```

### requirements.txt

```text
requests
python-nmap
colorama
tabulate
```

---

## Running the Project

```bash
python scanner.py
```

Example:

```text
Enter IP Address: 192.168.1.10

Scanning...

[OPEN] Port 80
[CLOSED] Port 21
[CLOSED] Port 22
[OPEN] Port 443

====================
SCAN COMPLETE
====================
```

---

## Common Ports

| Port | Service        |
| ---- | -------------- |
| 21   | FTP            |
| 22   | SSH            |
| 23   | Telnet         |
| 25   | SMTP           |
| 53   | DNS            |
| 80   | HTTP           |
| 110  | POP3           |
| 135  | RPC            |
| 139  | NetBIOS        |
| 443  | HTTPS          |
| 445  | SMB            |
| 3306 | MySQL          |
| 3389 | RDP            |
| 5432 | PostgreSQL     |
| 8080 | HTTP Alternate |

---

## Learning Outcomes

This project helps students understand:

* Computer Networks
* TCP/IP Protocol
* Socket Programming
* Port Scanning
* Network Security Fundamentals
* Cybersecurity Reconnaissance Concepts
* Python Programming

---

## Future Enhancements

* GUI using Tkinter
* Multithreaded Scanning
* PDF Report Generation
* CSV Export
* Host Discovery
* Service Banner Detection
* Real-Time Dashboard
* Scan History Database

---

## Disclaimer

This project is intended solely for educational purposes and should only be used on systems and networks for which you have explicit authorization.

---

## Author

MCA Cybersecurity Student Project
Python Based Network & Port Scanner
