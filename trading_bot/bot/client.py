import os

from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

API_KEY_ENV = "BINANCE_API_KEY"
API_SECRET_ENV = "BINANCE_API_SECRET"


def get_client() -> Client:
    """
    Create and return an authenticated Binance Futures Testnet client.
    """

    api_key = os.getenv(API_KEY_ENV)
    api_secret = os.getenv(API_SECRET_ENV)

    if not api_key:
        raise ValueError(
            f"Environment variable '{API_KEY_ENV}' not found."
        )

    if not api_secret:
        raise ValueError(
            f"Environment variable '{API_SECRET_ENV}' not found."
        )

    return Client(
        api_key=api_key,
        api_secret=api_secret,
        testnet=True,
    )