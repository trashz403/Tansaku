# 🥷 Tansaku (探索)

**Tansaku** is an automated reconnaissance pipeline designed to streamline common bug bounty and pentesting workflows. It chains multiple tools together and executes them sequentially—only proceeding when each step succeeds.

> ⚡ Built for speed, simplicity, and real-world recon usage.

---

## 🚀 Features

* 🔗 Sequential execution of recon tools
* ❌ Stops automatically on failure
* 📂 Organized output files
* ⚡ Optimized command pipeline (no redundant steps)
* 🧠 Designed for bug bounty reconnaissance

---

## 🛠️ Tools Used (Pre-requisites)

Make sure the following tools are installed before running Tansaku:

* subfinder – Subdomain enumeration
* httpx – Alive host detection
* gau – URL collection
* uro – URL filtering & cleanup
* anew – Deduplication
* jq – JSON parsing
* curl – HTTP requests
* grep – Pattern filtering
* Python – Script execution
* SecretFinder – Extract secrets from JavaScript files

---

## 📦 Installation

### 🔹 Install dependencies (Arch / Garuda)

```bash
sudo pacman -S subfinder httpx gau jq curl grep python
yay -S anew
pip install uro
```

### 🔹 Install SecretFinder

```bash
git clone https://github.com/m4ll0k/SecretFinder.git ~/scripts/SecretFinder
cd ~/scripts/SecretFinder
pip install -r requirements.txt
```

---

## ⚙️ Usage

1. Create a file containing target domains:

```bash
echo "example.com" > domains.txt
```

2. Run the script:

```bash
python3 tansaku.py
```

3. Enter your domain file when prompted.

---

## 📂 Output Files

* `subdomains.txt` → All discovered subdomains
* `subdomains_alive.txt` → Live hosts
* `params.txt` → Collected URLs
* `filterparam.txt` → Cleaned URLs
* `jsfiles.txt` → JavaScript files
* `secret.txt` → Extracted secrets

---

## ⚠️ Disclaimer

This tool is intended for **educational purposes and authorized testing only**.
Do not use it against targets without proper permission.

---

## 🤖 Acknowledgment

This script was generated with the assistance of **ChatGPT (OpenAI)**.

---

## 💡 Future Improvements

* Parallel execution support
* Modular plugin system
* CLI argument support (`-d domains.txt`)
* Dockerized environment
* Integrated recon dashboard

---

## ⭐ Contribute

Feel free to fork, improve, and submit pull requests!

