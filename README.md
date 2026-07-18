# 🚀 Brave Trace

<p align="center">

**Cross-platform Network Route Intelligence CLI**

Fast • Lightweight • Beautiful Terminal Output • Open Source

[![PyPI](https://img.shields.io/pypi/v/brave-trace?style=for-the-badge)](https://pypi.org/project/brave-trace/)
![Python](https://img.shields.io/pypi/pyversions/brave-trace?style=for-the-badge)
![License](https://img.shields.io/github/license/PratikRajputBrave/brave-route-intelligence?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-blue?style=for-the-badge)

</p>

---

## 📖 Overview

Brave Trace is a modern command-line tool for analyzing network routes with intelligent insights.

It combines **Traceroute**, **ASN Lookup**, **Reverse DNS Resolution**, and **Route Classification** into a clean, colorful terminal interface powered by Rich.

Perfect for:

- 👨‍💻 Network Engineers
- 🔐 Cybersecurity Professionals
- 🛡️ SOC Analysts
- 🎓 Students
- 🧑‍💻 Developers
- 🌐 Anyone interested in networking

---

# ✨ Features

- 🌍 Cross Platform
- ⚡ Fast Traceroute
- 🛰️ Reverse DNS Lookup
- 🏢 ASN Detection
- 🌐 ISP Identification
- 📡 Route Classification
- 🎨 Beautiful Rich Terminal Output
- 📦 Install from PyPI
- 🔓 Open Source

---

# ⚡ Quick Installation

## 🪟 Windows

```console
PS> pip install brave-trace

PS> brave-trace trace google.com
```

---

## 🐧 Linux

Recommended:

```console
pipx install brave-trace

brave-trace trace google.com
```

Alternative:

```console
python3 -m venv venv

source venv/bin/activate

pip install brave-trace

brave-trace trace google.com
```

---

## 🐉 Kali Linux

Kali Linux follows **PEP 668**, therefore installing Python CLI tools using **pipx** is recommended.

```console
sudo apt update

sudo apt install pipx

pipx install brave-trace

brave-trace trace google.com
```

---

## 🍎 macOS

```console
pip3 install brave-trace

brave-trace trace google.com
```

---

# 🎬 Quick Demo

## Install

```console
$ pip install brave-trace

Collecting brave-trace...
Downloading...
Installing...
Successfully installed brave-trace
```

---

## Verify Installation

```console
$ brave-trace --version

Brave Trace v0.1.0
```

---

## Run Your First Trace

```console
$ brave-trace trace 8.8.8.8

Tracing route...

──────────────────────────────────────────────────────

Hop 1
192.168.1.1
Gateway

Hop 2
103.xxx.xxx.xxx
ISP Edge

Hop 3
10.xxx.xxx.xxx
Private Backbone

Hop 4
74.125.xxx.xxx
Google Edge

Hop 5
8.8.8.8
Destination

──────────────────────────────────────────────────────

✓ Trace Complete
```

---

# 📘 Beginner Installation Guide

## Windows

### Step 1

Download Python from

https://python.org/downloads

While installing, enable

```
✔ Add Python to PATH
```

---

### Step 2

Open **PowerShell** or **Command Prompt**

---

### Step 3

Install Brave Trace

```console
pip install brave-trace
```

---

### Step 4

Verify Installation

```console
brave-trace --help
```

---

### Step 5

Run Your First Trace

```console
brave-trace trace google.com
```

---

# Ubuntu / Debian

### Step 1

Install Python and pipx

```console
sudo apt update

sudo apt install python3 python3-pip pipx
```

---

### Step 2

Install Brave Trace

```console
pipx install brave-trace
```

---

### Step 3

Run

```console
brave-trace trace google.com
```

---

# Kali Linux

### Step 1

Install pipx

```console
sudo apt update

sudo apt install pipx
```

---

### Step 2

Install Brave Trace

```console
pipx install brave-trace
```

---

### Step 3

Run

```console
brave-trace trace google.com
```

---

# macOS

### Step 1

Install Python

```console
brew install python
```

or download Python from

https://python.org

---

### Step 2

Install Brave Trace

```console
pip3 install brave-trace
```

---

### Step 3

Run

```console
brave-trace trace google.com
```

---

# 📖 Available Commands

| Command | Description |
|----------|-------------|
| `brave-trace trace <host>` | Trace any domain or IP |
| `brave-trace --help` | Display help menu |
| `brave-trace --version` | Show installed version |

---

# 📦 Upgrade

Using pip

```console
pip install --upgrade brave-trace
```

Using pipx

```console
pipx upgrade brave-trace
```

---

# 🗑️ Uninstall

Using pip

```console
pip uninstall brave-trace
```

Using pipx

```console
pipx uninstall brave-trace
```

---

# 🛠️ Development Setup

Clone the repository

```console
git clone https://github.com/PratikRajputBrave/brave-route-intelligence.git
```

Move into the project

```console
cd brave-route-intelligence
```

Install dependencies

```console
pip install -e .
```

Run

```console
brave-trace trace google.com
```

---

# 📂 Project Structure

```text
brave-route-intelligence/
│
├── brave_trace/
│   ├── core/
│   ├── lookups/
│   ├── models/
│   ├── output/
│   ├── utils/
│   ├── __init__.py
│   ├── __main__.py
│   └── main.py
│
├── tests/
├── examples/
├── README.md
├── LICENSE
├── requirements.txt
└── pyproject.toml
```

---

# 🧰 Built With

- Python 3
- Rich
- Requests
- ipwhois
- dnspython

---

# 🤝 Contributing

Contributions are welcome.

Feel free to:

- Report bugs
- Suggest new features
- Improve documentation
- Submit Pull Requests

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful,

⭐ **Star the repository**

and share it with others.

---

<p align="center">

Made with ❤️ by **Pratik Rajput**

</p>
