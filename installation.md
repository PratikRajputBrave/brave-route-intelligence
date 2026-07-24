# 📥 Installation

Brave Trace works on **Windows**, **Kali Linux**, **Ubuntu**, **Debian**, and **macOS**.

## 📋 Requirements

Before installing, make sure you have:

- Python **3.11** or later
- Git
- Internet connection

Check your Python version:

```bash
python --version
```

or

```bash
python3 --version
```

---

# 🪟 Windows

### Clone the repository

```powershell
git clone https://github.com/PratikRajputBrave/brave-route-intelligence.git
cd brave-route-intelligence
```

### (Optional) Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Brave Trace

```powershell
pip install -e .
```

### Verify installation

```powershell
brave-trace --help
```

### Run your first trace

```powershell
brave-trace trace google.com
```

---

# 🐉 Kali Linux / Ubuntu / Debian

### Install required packages

```bash
sudo apt update
sudo apt install git python3 python3-pip python3-venv -y
```

### Clone the repository

```bash
git clone https://github.com/PratikRajputBrave/brave-route-intelligence.git
cd brave-route-intelligence
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Brave Trace

```bash
pip install -e .
```

### Verify installation

```bash
brave-trace --help
```

### Run your first trace

```bash
brave-trace trace google.com
```

---

# 🍎 macOS

### Install Homebrew (if needed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Install Git and Python

```bash
brew install git python
```

### Clone the repository

```bash
git clone https://github.com/PratikRajputBrave/brave-route-intelligence.git
cd brave-route-intelligence
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Brave Trace

```bash
pip install -e .
```

### Verify installation

```bash
brave-trace --help
```

### Run your first trace

```bash
brave-trace trace google.com
```

---

# 🚀 Quick Examples

Trace a website

```bash
brave-trace trace google.com
```

Trace an IP address

```bash
brave-trace trace 8.8.8.8
```

IPv6 Trace

```bash
brave-trace trace 2001:4860:4860::8888 -6
```

Export as JSON

```bash
brave-trace trace google.com -f json -o report.json
```

Export as HTML

```bash
brave-trace trace google.com -f html -o report.html
```




> **Note**
>
> The repository is named **brave-route-intelligence**, while the command-line tool is **brave-trace**.
>
> After installation, use the `brave-trace` command to run the application.
