Binance Futures Testnet Trading Bot

A Python-based command-line trading bot for Binance USDT-M Futures Testnet. This project allows users to place Market and Limit orders, view account information, and inspect trading activity through a clean and modular architecture.

---

Features

Core Features

- Place Market Orders
- Place Limit Orders
- Support for BUY and SELL orders
- Command Line Interface (CLI)
- Input validation
- Structured logging
- Exception handling
- Modular project structure

Additional Features

- Display live market price before placing an order
- View recent order history
- View open orders
- View active futures positions
- View futures account balances

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── market.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── .env
├── .gitignore
├── cli.py
├── requirements.txt
└── README.md
```

---

Requirements

- Python 3.10+
- Binance Futures Testnet Account
- Binance Testnet API Key & Secret

---

Installation

Clone the repository:

git clone <https://github.com/paxzillionsolutions-jpg/binance-futures-trading-bot.git>
cd trading_bot

Create a virtual environment:

python -m venv venv

Activate the virtual environment:

Windows

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

---

Environment Variables

Create a ".env" file in the project root.

BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET

---

Usage

View Account Balance

python cli.py --balance

---

View Active Positions

python cli.py --positions

---

View Order History

python cli.py --symbol BTCUSDT --history

---

View Open Orders

python cli.py --symbol BTCUSDT --open-orders

---

Place a Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

---

Place a Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000

---

Logging

All API requests, responses, and errors are logged to:

logs/trading.log

---

Error Handling

The application validates:

- Invalid trading side
- Invalid order type
- Missing limit price
- Invalid quantity
- Invalid trading symbol
- Binance API errors
- Network and unexpected exceptions

---

Assumptions

- The application uses Binance USDT-M Futures Testnet.
- API credentials are stored securely in a ".env" file.
- Internet connectivity is required.
- Users have sufficient testnet balance before placing orders.

---

Technologies Used

- Python 3
- python-binance
- python-dotenv
- argparse
- logging

---

Future Improvements

- Stop-Limit Orders
- Take Profit / Stop Loss Orders
- Order Cancellation
- Portfolio Dashboard
- Unit Tests
- Docker Support

---

Author

Developed as part of the Python Developer Application Task for PrimeTrade.ai.