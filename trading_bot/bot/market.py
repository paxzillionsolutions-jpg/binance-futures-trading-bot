from binance.exceptions import BinanceAPIException

from bot.client import get_client
from bot.logging_config import setup_logger


logger = setup_logger()


class MarketManager:
    """
    Handles market data and order queries.
    """

    def __init__(self):
        self.client = get_client()

    def get_live_price(self, symbol: str) -> float:
        """
        Fetch current market price for a symbol.
        """

        try:

            ticker = self.client.futures_symbol_ticker(symbol=symbol)

            price = float(ticker["price"])

            logger.info(
                f"Live Price | Symbol={symbol} | Price={price}"
            )

            return price

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")
            raise

    def get_order_history(self, symbol: str, limit: int = 10):
        """
        Fetch recent order history.
        """

        try:

            orders = self.client.futures_get_all_orders(
                symbol=symbol,
                limit=limit
            )

            logger.info(
                f"Fetched {len(orders)} orders for {symbol}"
            )

            return orders

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")
            raise

    def get_open_orders(self, symbol: str):
        """
        Fetch all open orders.
        """

        try:

            orders = self.client.futures_get_open_orders(
                symbol=symbol
            )

            logger.info(
                f"Fetched {len(orders)} open orders for {symbol}"
            )

            return orders

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")
            raise

    def get_positions(self):
        """
        Fetch all active futures positions.
        """

        try:

            positions = self.client.futures_position_information()

            active_positions = [
                position
                for position in positions
                if float(position["positionAmt"]) != 0
            ]

            logger.info(
                f"Fetched {len(active_positions)} active positions."
            )

            return active_positions

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")
            raise

    def get_balances(self):
        """
        Fetch futures account balances.
        """

        try:

            account = self.client.futures_account()

            balances = [
                asset
                for asset in account["assets"]
                if float(asset["walletBalance"]) > 0
            ]

            logger.info(
                f"Fetched {len(balances)} account balances."
            )

            return balances

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")
            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")
            raise