<div align="center">
  <img src="assets/logo.svg" alt="Movie Flow Logo" width="120" />

  # 🎬 Movie Flow AI

  **Multi-Threaded Account Automation & Workflow Management Suite**

  [![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
  [![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-06B6D4.svg?style=flat-square)](https://github.com/TomSchimansky/CustomTkinter)
  [![Selenium](https://img.shields.io/badge/Automation-Selenium-43B02A.svg?style=flat-square&logo=selenium&logoColor=white)](https://www.selenium.dev/)
  [![License](https://img.shields.io/badge/License-MIT-F59E0B.svg?style=flat-square)](LICENSE)

  Built by **Jarot**
</div>

---

## 🚀 Key Features

- **Modern Dark Mode GUI:** CustomTkinter interface with a Neon Cyan theme (`ui/theme.py`, `ui/app_ui.py`).
- **Concurrent Execution:** Uses `ThreadPoolExecutor` so automation runs smoothly without freezing the GUI.
- **Temporary Email Integration:** Integrates with the GuerrillaMail API (`core/email_service.py`) to fetch verification codes and confirmation links automatically.
- **Stealth Selenium Configuration:** Browser setup (`core/account_creator.py`) configured to reduce automation fingerprinting.
- **Real-Time Metrics & Live Log:** Tracks target, succeeded, and failed counts alongside timestamped dashboard logs.
- **Graceful Shutdown:** Emergency stop action cleanly closes active browser sessions.

---

## 📁 Project Structure

```text
MovieFlow/
├── assets/                  # SVG icons & logo
│   ├── logo.svg
│   ├── play.svg
│   └── stop.svg
├── core/                    # Automation & email backend services
│   ├── __init__.py
│   ├── email_service.py     # GuerrillaMail API client & verification parser
│   └── account_creator.py   # Selenium automation & browser session manager
├── ui/                      # CustomTkinter presentation layer
│   ├── __init__.py
│   ├── theme.py             # Dark Mode / Neon Cyan color palette & fonts
│   └── app_ui.py            # Dashboard UI components
├── config.py                # Application configuration & timeouts
├── main.py                  # Entry point & thread pool controller
├── MovieFlow.spec           # PyInstaller configuration
├── requirements.txt         # Python dependencies
├── icon.ico                 # Application icon
└── README.md                # Project documentation
```

---

## 🛠️ Prerequisites & Installation

### 1. System Requirements
- Python 3.10+ (Python 3.11 recommended)
- Google Chrome installed

### 2. Clone Repository
```bash
git clone https://github.com/Jarotttttt/MovieFlow.git
cd MovieFlow
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the App
```bash
python main.py
```

---

## 📦 Build Standalone Executable (.exe)

Package the application with PyInstaller:

```bash
pip install pyinstaller
pyinstaller MovieFlow.spec
```

The executable is output to `dist/MovieFlow.exe`.

---

## ⚙️ Configuration

Default settings can be adjusted in `config.py`:
- `DEFAULT_PASSWORD`: Default password used during account creation.
- `EMAIL_VERIFY_TIMEOUT`: Timeout in seconds for verification email polling.
- `WEB_DRIVER_TIMEOUT`: Selenium element wait timeout in seconds.

---

## 📝 License & Disclaimer

Licensed under the [MIT License](LICENSE).

> **Disclaimer:** Provided for educational purposes and personal workflow testing. Users are responsible for complying with third-party platform terms of service.

<br>
<p align="center"><b>© 2026 Jarot - All Rights Reserved.</b></p>
