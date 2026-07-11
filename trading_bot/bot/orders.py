import time

from binance.exceptions import BinanceAPIException

from bot.client import get_client
from bot.logging_config import setup_logger


logger = setup_logger()


class OrderManager:

    def __init__(self):
        self.client = get_client()

    def _fetch_order_details(self, symbol, order_id):
        """
        Fetch latest order details from Binance.
        """

        time.sleep(1)

        order_details = self.client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )

        logger.info(
            f"""
================ ORDER DETAILS ================
Order ID      : {order_details.get('orderId')}
Status        : {order_details.get('status')}
Symbol        : {order_details.get('symbol')}
Side          : {order_details.get('side')}
Type          : {order_details.get('type')}
Executed Qty  : {order_details.get('executedQty')}
Average Price : {order_details.get('avgPrice')}
===============================================
"""
        )

        return order_details

    def place_market_order(self, symbol, side, quantity):

        try:

            logger.info(
                f"MARKET Order Request | Symbol={symbol} | Side={side} | Qty={quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(
                f"Order Created Successfully | Order ID={response['orderId']}"
            )

            return self._fetch_order_details(
                symbol,
                response["orderId"]
            )

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")

            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")

            raise

    def place_limit_order(self, symbol, side, quantity, price):

        try:

            logger.info(
                f"LIMIT Order Request | Symbol={symbol} | Side={side} | Qty={quantity} | Price={price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(
                f"Order Created Successfully | Order ID={response['orderId']}"
            )

            return self._fetch_order_details(
                symbol,
                response["orderId"]
            )

        except BinanceAPIException as e:

            logger.error(f"Binance API Error: {e}")

            raise

        except Exception as e:

            logger.exception(f"Unexpected Error: {e}")

            raise