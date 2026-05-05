# AssetFinder

<p align="center">
  <img src="https://img.shields.io/badge/brand-%232980B9-blue" alt="Primary Brand Color" />
  <img src="https://img.shields.io/badge/brand-%233498DB-lightblue" alt="Secondary Brand Color" />
</p>

---

## 🎯 Overview
**AssetFinder** is a fast, multi‑threaded directory enumeration tool for penetration testing and security assessments. It reads a wordlist of potential paths, appends each entry to a target URL, and optionally displays HTTP status codes and response bodies.

---

## 🎨 Brand Colors
- **Primary:** `#2980B9`
- **Secondary:** `#3498DB`

These colors are reflected in the CLI banner and can be used for documentation, presentations, or custom themes.

---

## 🧭 Why This Name Works
*PathFinder* evokes a sense of exploration and technical prowess, perfectly capturing the essence of directory scanning and penetration testing tools. The name implies systematic discovery and navigation through web infrastructures.

---

## 💻 Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/assetfinder.git
cd assetfinder

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage
```bash
python main.py -host <TARGET_URL> -wordlist <WORDLIST> [options]
```

### Options
- `-host` **(required)** – Target URL or IP address.
- `-wordlist` **(required)** – Path to the wordlist file.
- `-sc` – Show status code (and response body) for each request.
- `-mc <code>` – Only display responses that match the specified HTTP status code.
- `-timeout <seconds>` – Request timeout (default: 1).
- `-threads <num>` – Number of concurrent threads (default: 5).

### Example
```bash
python main.py -host https://example.com -wordlist wordlist.txt -sc -mc 200 -threads 10
```
This will enumerate all paths from `wordlist.txt` against `https://example.com`, displaying the full response for any HTTP 200 results.

---

## 📜 License
This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---

*Created with ❤️ by @ForwardEcho*
