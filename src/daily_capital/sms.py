"""Twilio SMS delivery."""

import os
import time

REQUIRED_ENV = (
    "TWILIO_ACCOUNT_SID",
    "TWILIO_AUTH_TOKEN",
    "TWILIO_FROM",
    "SMS_TO_NUMBER",
)

_RETRY_DELAY_SECONDS = 10


def have_credentials() -> bool:
    return all(os.environ.get(key) for key in REQUIRED_ENV)


def send_sms(body: str) -> str:
    from twilio.rest import Client

    client = Client(
        os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"]
    )
    last_error: Exception | None = None
    for attempt in (1, 2):
        try:
            message = client.messages.create(
                to=os.environ["SMS_TO_NUMBER"],
                from_=os.environ["TWILIO_FROM"],
                body=body,
            )
            print(f"Sent message SID {message.sid}")
            return message.sid
        except Exception as error:  # noqa: BLE001 - retry then surface
            last_error = error
            print(f"Send attempt {attempt} failed: {error}")
            if attempt == 1:
                time.sleep(_RETRY_DELAY_SECONDS)
    raise RuntimeError("SMS send failed after retry") from last_error
