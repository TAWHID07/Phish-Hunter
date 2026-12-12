# Phish-Hunter

![Version](https://img.shields.io/badge/Version-1.0-blue)
![Python](https://img.shields.io/badge/Python-3.x-brightgreen)
![Status](https://img.shields.io/badge/Status-Active-success)

This tool is designed for **Phishing & Malicious URL Detection** across 250 security vectors.
It works on **Termux, Linux, and Windows** with zero external dependencies.

---

## 📌 Features:

### ✅ URL & Threat Analysis:
* **250-Vector Detection:** Checks URL structure, obfuscated IPs (Hex/Octal/DWORD), Punycode/IDN homographs, and brand typosquatting
* **Live DNS & WHOIS/RDAP:** Verifies domain age, registrar reputation, SPF/DMARC records, and Fast-Flux TTLs
* **SSL/TLS & Live Page Inspection:** Detects untrusted certificates, hidden iframes, credential-harvesting forms, and Telegram/Discord webhook exfiltration
* **Interactive CLI:** Includes verification system and live time, date, battery, disk, and RAM monitor

---

## 🛠️ Installation:

### 📱 Termux / Android:
    pkg update && pkg upgrade -y
    pkg install python git -y
    git clone https://github.com/TAWHID07/Phish-Hunter.git
    cd Phish-Hunter
    pip install -r requirements.txt
    python3 phish_check.py

### 💻 Linux / Windows:
    git clone https://github.com/TAWHID07/Phish-Hunter.git
    cd Phish-Hunter
    pip install -r requirements.txt
    python3 phish_check.py

---

## ⚠️ Disclaimer:
This tool is created strictly for **educational and security research purposes only**. Do not use it for any unauthorized or illegal activities. **The author is not responsible or liable for any misuse, damage, or illegal activities conducted using this tool.** Users are solely responsible for complying with all applicable laws.

---

## 👤 Author & Credits:
* **Developer:** T4WH1D BHAI (`@TAWHID07`)
* **Since:** 2019
* **GitHub:** [TAWHID07/Phish-Hunter](https://github.com/TAWHID07/Phish-Hunter)
