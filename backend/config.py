import os
from dotenv import load_dotenv

load_dotenv()

# === Binance Testnet Configuration ===
BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET", "")
BINANCE_TESTNET = os.getenv("BINANCE_TESTNET", "true") == "true"

# === Trading Configuration ===
TRADING_PAIR = os.getenv("TRADING_PAIR", "BTCUSDT")
TRADE_QUANTITY = float(os.getenv("TRADE_QUANTITY", "0.001"))
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "dev-secret")

# === Strategy Parameters ===
RSI_PERIOD = 14
RSI_OVERSOLD = 30
RSI_OVERBOUGHT = 70
EMA_FAST = 12
EMA_SLOW = 26
SMA_PERIOD = 50

# === Server Configuration ===
HOST = "0.0.0.0"
PORT = 8000
RELOAD = True

# === Data Paths ===
TRADES_FILE = "data/trades.json"
LOGS_FILE = "logs/webhook.log"
