import argparse

from bot.logging_config import setup_logger
from bot.market import MarketManager
from bot.orders import OrderManager
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)

logger = setup_logger()


def print_success(response):

    avg_price = response.get("avgPrice")

    if not avg_price or avg_price == "0.00":
        avg_price = "N/A"

    print("\n===================================")
    print("✅ ORDER PLACED SUCCESSFULLY")
    print("===================================")

    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Symbol        : {response.get('symbol')}")
    print(f"Side          : {response.get('side')}")
    print(f"Type          : {response.get('type')}")
    print(f"Original Qty  : {response.get('origQty')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Average Price : {avg_price}")


def show_history(symbol):

    market = MarketManager()

    orders = market.get_order_history(symbol)

    print("\n========== RECENT ORDERS ==========")

    if not orders:
        print("No order history found.")
        return

    print(f"{'Order ID':<15}{'Side':<8}{'Type':<10}{'Status':<10}")

    for order in orders[-10:]:
        print(
            f"{order['orderId']:<15}"
            f"{order['side']:<8}"
            f"{order['type']:<10}"
            f"{order['status']:<10}"
        )


def show_open_orders(symbol):

    market = MarketManager()

    orders = market.get_open_orders(symbol)

    print("\n========== OPEN ORDERS ==========")

    if not orders:
        print("No open orders.")
        return

    print(f"{'Price':<15}{'Qty':<12}{'Side':<8}{'Status':<10}")

    for order in orders:

        print(
            f"{order['price']:<15}"
            f"{order['origQty']:<12}"
            f"{order['side']:<8}"
            f"{order['status']:<10}"
        )


def show_positions():

    market = MarketManager()

    positions = market.get_positions()

    print("\n========== ACTIVE POSITIONS ==========")

    if not positions:
        print("No active positions.")
        return

    print(
        f"{'Symbol':<12}"
        f"{'Qty':<12}"
        f"{'Entry':<15}"
        f"{'PnL':<15}"
        f"{'Leverage':<10}"
    )

    for position in positions:

        leverage = position.get("leverage", "N/A")

        print(
            f"{position.get('symbol', 'N/A'):<12}"
            f"{position.get('positionAmt', '0'):<12}"
            f"{position.get('entryPrice', '0'):<15}"
            f"{position.get('unRealizedProfit', '0'):<15}"
            f"{leverage:<10}"
        )


def show_balance():

    market = MarketManager()

    balances = market.get_balances()

    print("\n========== ACCOUNT BALANCE ==========\n")

    print(f"{'Asset':<10}{'Wallet Balance':<20}")
    print("-" * 30)

    for asset in balances:

        print(
            f"{asset['asset']:<10}"
            f"{asset['walletBalance']:<20}"
        )


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", help="Trading Symbol")
    parser.add_argument("--side", help="BUY or SELL")
    parser.add_argument("--type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, help="Order Quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT order")

    parser.add_argument(
        "--history",
        action="store_true",
        help="Show recent orders"
    )

    parser.add_argument(
        "--open-orders",
        action="store_true",
        help="Show open orders"
    )

    parser.add_argument(
        "--positions",
        action="store_true",
        help="Show active futures positions"
    )

    parser.add_argument(
        "--balance",
        action="store_true",
        help="Show Futures account balances"
    )

    args = parser.parse_args()

    try:

        # Commands that don't require symbol

        if args.balance:
            show_balance()
            return

        if args.positions:
            show_positions()
            return

        # Commands below require symbol

        if not args.symbol:
            raise ValueError("Symbol is required.")

        symbol = args.symbol.upper()

        if args.history:
            show_history(symbol)
            return

        if args.open_orders:
            show_open_orders(symbol)
            return

        if not args.side:
            raise ValueError("Side is required.")

        if not args.type:
            raise ValueError("Order type is required.")

        if args.quantity is None:
            raise ValueError("Quantity is required.")

        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        market = MarketManager()

        current_price = market.get_live_price(symbol)

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol        : {symbol}")
        print(f"Current Price : {current_price:.2f} USDT")
        print(f"Side          : {side}")
        print(f"Type          : {order_type}")
        print(f"Quantity      : {quantity}")

        if order_type == "LIMIT":
            print(f"Limit Price   : {price}")

        print("===================================")

        manager = OrderManager()

        if order_type == "MARKET":

            response = manager.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
            )

        else:

            response = manager.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price,
            )

        print_success(response)

    except Exception as e:

        logger.error(str(e))

        print("\n===================================")
        print("❌ ORDER FAILED")
        print("===================================")
        print(f"Reason : {e}")


if __name__ == "__main__":
    main()