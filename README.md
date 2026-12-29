# Communication Python SDK

Python client for eBay feedback, buyer-seller messages, and notifications.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-communication-python-sdk/):

```bash
pip install ebay-communication-python-sdk
```

## Usage

```python
from ebay_communication import CommunicationClient, CommunicationConfiguration

config = CommunicationConfiguration()
config.set_access_token("<user access token>")
client = CommunicationClient(config)
```

The facade exposes `client.feedback`, `client.message`, `client.notification`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
