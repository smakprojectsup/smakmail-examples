# SmakMail persistent mailbox API, IMAP and POP3 examples

Examples, OpenAPI and a small Python client for SmakMail persistent receive-only mailboxes.

SmakMail provides managed mailboxes for registrations, verification codes and inbound-email automation. Mailboxes are issued with login/password credentials and can be accessed through Webmail, IMAP, POP3 and the SmakMail HTTP API.

SmakMail is not an outbound SMTP service and does not sell pre-existing Gmail or Outlook accounts. The core product is persistent receive-only mailboxes on SmakMail-managed domain pools. Compatibility with any specific third-party service is not guaranteed.

## Install the Python client

```bash
python -m pip install smakmail-client
```

PyPI:

- https://pypi.org/project/smakmail-client/

Source install:

```bash
python -m pip install git+https://github.com/smakprojectsup/smakmail-examples.git
```

## Protocols

- IMAP: `imap.smakmail.com`, port `993`, SSL/TLS
- POP3: `pop3.smakmail.com`, port `995`, SSL/TLS
- Login: full mailbox email address
- Password: mailbox password from the issued order
- HTTP API base URL: `https://api.smakmail.com/api/v1`

SmakMail mailboxes are receive-only. These examples do not configure SMTP or outbound sending.

## Examples

- `examples/imap_read.py` — list recent message headers over IMAP without marking messages as read
- `examples/pop3_list.py` — list messages over POP3 without deleting them
- `examples/tls_check.sh` — verify TLS connectivity to IMAP and POP3
- `examples/api_read.py` — read mailbox messages and the latest extracted verification code through the HTTP API
- `.env.example` — environment variable names used by the scripts

## Python API client

Read incoming messages and the latest extracted code from an existing mailbox using Python 3.10 or later. Set your API token, full mailbox email and current mailbox password, then run the example from the repository root:

```bash
export SMAKMAIL_API_KEY='replace_with_your_api_token'
export SMAKMAIL_EMAIL='mailbox@example.com'
export SMAKMAIL_MAILBOX_PASSWORD='replace_with_current_mailbox_password'
PYTHONPATH=src python3 examples/api_read.py
```

This example uses Python's standard library. It makes two authenticated GET requests and prints their JSON results. An empty inbox or missing code depends on the live mailbox contents. Keep the output private because it may contain message data or verification codes. The script reads exported environment variables. A `.env` file requires loading it into your environment first.

The current mailbox password is required for mailbox reads even when you already have an API token. See the [API documentation](https://smakmail.com/en/docs/api) and [live API OpenAPI](https://api.smakmail.com/api/v1/openapi.json).

Example:

```python
import os

from smakmail_client import SmakMailClient

client = SmakMailClient(os.environ["SMAKMAIL_API_KEY"])

messages = client.mailbox_messages(
    os.environ["SMAKMAIL_EMAIL"],
    mailbox_password=os.environ["SMAKMAIL_MAILBOX_PASSWORD"],
)
print(messages)

latest_code = client.mailbox_latest_code(
    os.environ["SMAKMAIL_EMAIL"],
    mailbox_password=os.environ["SMAKMAIL_MAILBOX_PASSWORD"],
)
print(latest_code)
```

The API key is sent as `Authorization: Bearer <API_KEY>` and identifies the API caller. Send the mailbox's current password as `X-Mailbox-Password` on mailbox reads. Reading a mailbox owned by another SmakMail account with mailbox credentials is a Developer API capability and does not grant access to that owner's account, billing, API keys or mailbox management.

The client intentionally returns the live API JSON as-is instead of freezing response schemas in this repository.

## OpenAPI

`openapi.yaml` provides a partial OpenAPI 3.1 description of the verified public read surface used by the Python client:

- `GET /me`
- `GET /mailbox/messages?email=...`
- `GET /mailbox/latest-code?email=...`

The spec deliberately leaves response bodies open-ended instead of inventing undocumented fields.

## Documentation

API:

- https://smakmail.com/en/docs/api
- https://smakmail.com/en/email-api

IMAP and POP3:

- https://smakmail.com/en/docs/imap
- https://smakmail.com/en/docs/pop3

Product overview:

- [Buy SmakMail mailboxes](https://smakmail.com/en/buy-email-accounts?utm_source=github&utm_medium=referral&utm_campaign=smk704_github_buy_en_v1&utm_content=readme_buy)
- https://smakmail.com/en/smakmail-mailboxes

## Security

Do not commit real API keys or mailbox credentials. Use environment variables or a local `.env` file excluded from version control.

## About SmakMail

https://smakmail.com
