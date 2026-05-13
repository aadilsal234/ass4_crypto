import logging
import os
from datetime import datetime

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/webhook.log"),
        logging.StreamHandler()  # Also print to console
    ]
)

logger = logging.getLogger(__name__)

def log_signal(signal_type, price, timestamp, symbol):
    """Log incoming webhook signal"""
    logger.info(f"SIGNAL RECEIVED - Type: {signal_type}, Price: {price}, Symbol: {symbol}, Time: {timestamp}")

def log_trade(signal_type, order_id, status, quantity, price):
    """Log trade execution"""
    logger.info(f"TRADE EXECUTED - Signal: {signal_type}, OrderID: {order_id}, Status: {status}, Qty: {quantity}, Price: {price}")

def log_error(error_message):
    """Log errors"""
    logger.error(f"ERROR - {error_message}")

def log_balance(balance):
    """Log account balance check"""
    logger.info(f"BALANCE CHECK - USDT: {balance}")
