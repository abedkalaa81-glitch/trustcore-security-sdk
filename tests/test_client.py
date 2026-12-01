
import unittest
from unittest.mock import patch

import httpx

from trustcore import TrustcoreClient
from trustcore.exceptions import (
    AuthenticationError,
    RateLimitError,
    APIError,
    NetworkError,
)


class TestTrustcoreClient(unittest.TestCase):

    def setUp(self):
        self.client = TrustcoreClient(api_key="test-key")

    def test_empty_content(self):
        with self.assertRaises(ValueError):
            self.client.scan("")

    def test_invalid_direction(self):
        with self.assertRaises(ValueError):
            self.client.scan("Hello", direction="invalid")

    @patch("trustcore.client.httpx.post")
    def test_successful_scan(self, mock_post):
        mock_post.return_value = httpx.Response(
            200, json={"decision": "ALLOW"}
        )
        result = self.client.scan("Hello")
        self.assertEqual(result["decision"], "ALLOW")
        self.assertEqual(
            mock_post.call_args.kwargs["json"],
            {"content": "Hello", "direction": "inbound"},
        )

    @patch("trustcore.client.httpx.post")
    def test_authentication_error(self, mock_post):
        mock_post.return_value = httpx.Response(401)
        with self.assertRaises(AuthenticationError):
            self.client.scan("Hello")

    @patch("trustcore.client.httpx.post")
    def test_rate_limit(self, mock_post):
        mock_post.return_value = httpx.Response(429)
        with self.assertRaises(RateLimitError):
            self.client.scan("Hello")

    @patch("trustcore.client.httpx.post")
    def test_server_error(self, mock_post):
        mock_post.return_value = httpx.Response(500)
        with self.assertRaises(APIError):
            self.client.scan("Hello")

    @patch("trustcore.client.httpx.post")
    def test_network_error(self, mock_post):
        mock_post.side_effect = httpx.ConnectError(
            "Connection failed"
        )
        with self.assertRaises(NetworkError):
            self.client.scan("Hello")


if __name__ == "__main__":
    unittest.main()
