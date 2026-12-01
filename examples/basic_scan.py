
import json

from trustcore import TrustcoreClient
from trustcore.exceptions import TrustcoreError


def main():
    try:
        client = TrustcoreClient()

        result = client.scan(
            content="Hello, how can I reset my password?",
            direction="inbound",
        )

        print(json.dumps(result, indent=2))

    except TrustcoreError as error:
        print(f"Trustcore error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
