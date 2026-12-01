
import os
import httpx

from .exceptions import (
    AuthenticationError,
    RateLimitError,
    APIError,
    NetworkError,
)


class TrustcoreClient:
    """Python client for Trustcore AI Security API."""

    def __init__(self, api_key=None, timeout=10.0):
        self.api_key = api_key or os.getenv("TRUSTCORE_API_KEY")

        if not self.api_key:
            raise AuthenticationError("API key is required.")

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

        try:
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
        except httpx.RequestError:
            raise NetworkError("Unable to reach Trustcore API.") from None

        if response.status_code in (401, 403):
            raise AuthenticationError("Authentication or access denied.")

        if response.status_code == 429:
            raise RateLimitError("API rate limit exceeded.")

        if not response.is_success:
            raise APIError(
                f"API returned HTTP {response.status_code}."
            )

        try:
            result = response.json()
        except ValueError:
            raise APIError("Invalid API response.") from None

        if not isinstance(result, dict):
            raise APIError("Unexpected API response format.")

        return result
