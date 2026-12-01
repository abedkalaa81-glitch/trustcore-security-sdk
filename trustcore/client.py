
import os
import httpx


class TrustcoreClient:
    """Python client for Trustcore AI Security API."""

    def __init__(self, api_key=None, timeout=10.0):
        self.api_key = api_key or os.getenv("TRUSTCORE_API_KEY")

        if not self.api_key:
            raise ValueError("Trustcore API key is required.")

        self.base_url = "https://api.trustcore.ai"
        self.timeout = timeout

    def scan(self, content, direction="inbound", model_target=None):
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Content must be a non-empty string.")

        if direction not in ("inbound", "outbound"):
            raise ValueError("Invalid scan direction.")

        payload = {
            "content": content,
            "direction": direction,
        }

        if model_target is not None:
            payload["model_target"] = model_target

        response = httpx.post(
            f"{self.base_url}/v1/scan",
            json=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            timeout=self.timeout,
            follow_redirects=False,
        )

        response.raise_for_status()
        return response.json()
