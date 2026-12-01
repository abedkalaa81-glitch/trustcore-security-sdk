
# Trustcore Security SDK

[![CI](https://github.com/abedkalaa81-glitch/trustcore-security-sdk/actions/workflows/ci.yml/badge.svg)](https://github.com/abedkalaa81-glitch/trustcore-security-sdk/actions)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

Open-source Python SDK for Trustcore AI Runtime Security.

## Overview

The Trustcore Security SDK helps developers integrate
AI security scanning into applications and LLM workflows.

## Features

- Inbound and outbound content scanning
- Optional model targeting
- API authentication
- Network error handling
- Rate limit handling
- Automated unit tests

## Installation

Python 3.10 or later is required.

```bash
pip install git+https://github.com/abedkalaa81-glitch/trustcore-security-sdk.git
```

## Authentication

Set your API key as an environment variable.

```bash
export TRUSTCORE_API_KEY="your-api-key"
```

Never commit real API keys to source control.

## Quick Start

```python
from trustcore import TrustcoreClient

client = TrustcoreClient()

result = client.scan(
    content="Hello, how can I reset my password?",
    direction="inbound"
)

print(result)
```

## Security

This SDK is an API integration client.
The underlying Trustcore security engine is proprietary.

Applications must handle security decisions and API
failures explicitly before forwarding content to LLMs.

## Development Status

Early development — version 0.1.0.

Automated unit tests use simulated API responses.
Live API compatibility is pending verification.

## Contributing

Bug reports, documentation improvements, tests,
and pull requests are welcome.

## License

MIT License.

## Website

https://trustcore.ai

Built in Windsor, Ontario, Canada.
