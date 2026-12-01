
class TrustcoreError(Exception):
    """Base exception for Trustcore SDK."""


class AuthenticationError(TrustcoreError):
    """Invalid or missing API credentials."""


class RateLimitError(TrustcoreError):
    """API rate limit exceeded."""


class APIError(TrustcoreError):
    """Unexpected API response."""


class NetworkError(TrustcoreError):
    """Network connection or timeout error."""
