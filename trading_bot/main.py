from bot.client import get_client
from bot.logging_config import setup_logger


logger = setup_logger()


def main():

    try:

        client = get_client()

        account = client.futures_account()

        logger.info("Connected Successfully")

        print("✅ Connected to Binance Futures Testnet")

        print(account["assets"][0])

    except Exception as e:

        logger.error(str(e))

        print("Connection Failed")

        print(e)


if __name__ == "__main__":
    main()