import re
import time
from typing import Callable, Optional, Tuple

import requests
from config import DEFAULT_USER_AGENT, EMAIL_VERIFY_TIMEOUT, GUERRILLA_BASE_URL, POLL_INTERVAL


class GuerrillaEmailService:
    """Client for GuerrillaMail temporary email service."""

    def __init__(self, user_agent: str = DEFAULT_USER_AGENT):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent})

    def get_email(self) -> Tuple[Optional[str], Optional[str]]:
        """Request a fresh temporary email address and session token."""
        try:
            resp = self.session.get(
                f"{GUERRILLA_BASE_URL}?f=get_email_address",
                timeout=15,
            )
            resp.raise_for_status()
            data = resp.json()
            return data.get("email_addr"), data.get("sid_token")
        except Exception:
            return None, None

    def get_inbox(self, sid_token: str) -> list:
        """Fetch email list for given session token."""
        try:
            resp = self.session.get(
                f"{GUERRILLA_BASE_URL}?f=get_email_list&offset=0&sid_token={sid_token}",
                timeout=15,
            )
            resp.raise_for_status()
            return resp.json().get("list", [])
        except Exception:
            return []

    def fetch_email_content(self, email_id: str, sid_token: str) -> dict:
        """Fetch detailed content for an individual email."""
        try:
            resp = self.session.get(
                f"{GUERRILLA_BASE_URL}?f=fetch_email&email_id={email_id}&sid_token={sid_token}",
                timeout=15,
            )
            resp.raise_for_status()
            return resp.json()
        except Exception:
            return {}

    def extract_verification_link(
        self,
        sid_token: str,
        timeout: int = EMAIL_VERIFY_TIMEOUT,
        stop_check: Optional[Callable[[], bool]] = None,
    ) -> Optional[str]:
        """
        Poll inbox until an activation/verification link is found in incoming mail,
        or until timeout is reached / stop requested.
        """
        start_time = time.time()
        link_regex = re.compile(
            r'(https?://[^\s"\'<>]+(?:activate|confirm|verify|verification)[^\s"\'<>]*)',
            re.IGNORECASE,
        )

        while time.time() - start_time < timeout:
            if stop_check and stop_check():
                return None

            messages = self.get_inbox(sid_token)
            for msg in messages:
                mail_id = msg.get("mail_id")
                if not mail_id:
                    continue

                content = self.fetch_email_content(mail_id, sid_token)
                body = (
                    content.get("mail_body")
                    or content.get("mail_body_html")
                    or ""
                )

                match = link_regex.search(body)
                if match:
                    return match.group(1)

            if stop_check and stop_check():
                return None

            time.sleep(POLL_INTERVAL)

        return None
