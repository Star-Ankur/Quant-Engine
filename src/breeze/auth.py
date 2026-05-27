from __future__ import annotations

from configs.settings import Settings

class BreezeAuthClient:
    def __init__(self, settings: Settings):
        self.settings = settings
        try:
            from breeze_connect import BreezeConnect
        except ImportError as exc:  # pragma: no cover - import failure handled at runtime
            raise ImportError(
                "breeze-connect is not installed. Install dependencies from requirements.txt"
            ) from exc

        self.client = BreezeConnect(api_key=settings.breeze_api_key)

    def authenticate(self):
        self.client.generate_session(
            api_secret=self.settings.breeze_secret_key,
            session_token=self.settings.breeze_session_id,
        )
        return self.client

    def check_connection(self) -> tuple[bool, str]:
        try:
            self.authenticate()
            # SDK responses differ by account; this call validates session/token quickly.
            profile = self.client.get_customer_details(api_session=self.settings.breeze_session_id)
            return True, str(profile)
        except Exception as exc:  # broad on purpose for transport/auth failures
            return False, str(exc)
