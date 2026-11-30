# ZC-328 Billboard

![Image Description](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSxwomKwKraB1BRPC-2yKrsUIFvZOCsNWQSjWUGrdaYyw&s=10)

A lightweight Python diagnostic and deployment tool built with [`adbutils`](https://github.com/DeadCoder-404/Billboard-Security.git) to connect wirelessly to **ZC-328** Android digital signage boards over TCP/IP, verify hardware models, and deploy web content.

> **Disclaimer:** This tool is intended strictly for authorized testing, diagnostics, and administration of digital signage hardware that you own or have explicit permission to manage.

---

## Features

- **Automatic Port Handling:** Connects to target IPs using ADB default port `5555` unless a custom port is specified.
- **Hardware Verification:** Checks `ro.product.model` before running commands to ensure the target is a `ZC-328` billboard (automatically disconnects if it is not).
- **Remote URL Deployment:** Launches web dashboards, media pages, or test URLs directly on the signage screen.
- **CLI Diagnostic Banner:** Clean terminal interface displaying protocol and target configuration.

---

## Prerequisites

- **Python 3.8+**
- **Android SDK Platform Tools** (`adb` installed and available in your system `PATH`)
- Network access to the target billboard over TCP/IP (default port `5555`)

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/DeadCoder-404/Billboard-Security.git
   cd Billboard-Security
   ```

2. **Install the required Python dependency:**
   ```bash
   pip install adbutils
   ```

---

## Usage

Run the script from your terminal:

```bash
python billboard_test.py
```

When prompted, enter the target billboard's IP address (with or without a port):

```text
================================================================================
  ____  _ _ _ _                         _   _____         _   
 | __ )(_) | | |__   ___   __ _ _ __ __| | |_   _|__  ___| |_ 
 |  _ \| | | | '_ \ / _ \ / _` | '__/ _` |   | |/ _ \/ __| __|
 | |_) | | | | |_) | (_) | (_| | | | (_| |   | |  __/\__ \ |_ 
 |____/|_|_|_|_.__/ \___/ \__,_|_|  \__,_|   |_|\___||___/\__|
                                                              
  [+] TARGET MODEL : ZC-328 MatherBord    [+] DEFAULT PORT : 5555
  [+] PROTOCOL     : TCP-IP               [+] Coder        : Mike (Nasa Cyber Hackers)
================================================================================

Enter Billboard IP: 192.168.1.50
Connecting to 192.168.1.50:5555...
Detected model: ZC-328
Device is a Billboard!
Opening the website!
Billboard is Hacked!
```

---
## License

MIT License — free to modify and use for authorized signage management and testing.
