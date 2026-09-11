import os
import sys

# ── App Metadata ─────────────────────────────────────────────────────────────
APP_NAME = "Movie Flow"
APP_VERSION = "v2.1"
APP_ID = "movieflow.app.1.0"

# ── Credentials & Defaults ───────────────────────────────────────────────────
DEFAULT_PASSWORD = "Rahasia123!"
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/127.0.0.0 Safari/537.36"
)

# ── URLs ─────────────────────────────────────────────────────────────────────
GUERRILLA_BASE_URL = "https://www.guerrillamail.com/ajax.php"
SIGNUP_URL = "https://movieflow.ai/signup"
LOGIN_URL = "https://movieflow.ai/login"

# ── Timeouts & Delays (Seconds) ──────────────────────────────────────────────
EMAIL_VERIFY_TIMEOUT = 120
POLL_INTERVAL = 2
WEB_DRIVER_TIMEOUT = 12


def resource_path(relative_path: str) -> str:
    """Get absolute path to resource, works for dev and for PyInstaller."""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(os.path.dirname(__file__))
    return os.path.join(base_path, relative_path)
