import os
import sys

from smakmail_client import SmakMailAPIError, SmakMailClient


def main() -> int:
    required = ("SMAKMAIL_API_KEY", "SMAKMAIL_EMAIL", "SMAKMAIL_MAILBOX_PASSWORD")
    missing = [name for name in required if not os.environ.get(name, "").strip()]
    if missing:
        print("Set required environment variables: " + ", ".join(missing), file=sys.stderr)
        return 2

    client = SmakMailClient(os.environ["SMAKMAIL_API_KEY"])
    email = os.environ["SMAKMAIL_EMAIL"]
    mailbox_password = os.environ["SMAKMAIL_MAILBOX_PASSWORD"]

    try:
        messages = client.mailbox_messages(email, mailbox_password=mailbox_password)
        print(messages)
        latest_code = client.mailbox_latest_code(email, mailbox_password=mailbox_password)
        print(latest_code)
    except SmakMailAPIError as exc:
        status = f"HTTP {exc.status}" if exc.status is not None else "network failure"
        print(f"SmakMail read failed ({status}). Check API access and mailbox credentials.", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
