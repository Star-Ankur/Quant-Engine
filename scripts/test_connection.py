from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from configs.settings import load_settings
from src.breeze.auth import BreezeAuthClient
from src.logger import configure_logger, logger


def main() -> int:
    try:
        settings = load_settings()
        configure_logger(settings.log_dir)

        encoded_api_key = urllib.parse.quote_plus(settings.breeze_api_key)
        login_url = f"https://api.icicidirect.com/apiuser/login?api_key={encoded_api_key}"
        logger.info("Constructed ICICI login URL with encoded API key")
        print(f"Login URL check: {login_url}")

        client = BreezeAuthClient(settings)
        ok, details = client.check_connection()

        if ok:
            logger.info("Breeze connection test passed")
            print("PASS: Breeze authentication successful")
            return 0

        logger.error("Breeze connection test failed: {}", details)
        print(f"FAIL: Breeze authentication failed. Details: {details}")
        return 1
    except Exception as exc:
        print(f"FAIL: Connection test setup failed. Details: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
