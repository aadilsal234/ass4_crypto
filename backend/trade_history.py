import json
import os
from datetime import datetime
from logger import logger, log_error

class TradeHistory:
    def __init__(self, filepath="data/trades.json"):
        self.filepath = filepath
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        # Initialize file if it doesn't exist
        if not os.path.exists(filepath):
            self._save_trades([])
    
    def _load_trades(self):
        """Load trades from JSON file"""
        try:
            with open(self.filepath, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        except Exception as e:
            log_error(f"Failed to load trades: {e}")
            return []
    
    def _save_trades(self, trades):
        """Save trades to JSON file"""
        try:
            with open(self.filepath, 'w') as f:
                json.dump(trades, f, indent=2)
        except Exception as e:
            log_error(f"Failed to save trades: {e}")
    
    def add_trade(self, signal, price, order_id, quantity, status="filled", avg_price=None):
        """
        Add a new trade to history
        Args:
            signal (str): 'buy' or 'sell'
            price (float): Signal price from TradingView
            order_id (str/int): Order ID from Binance
            quantity (float): Trade quantity
            status (str): Order status ('filled', 'simulated', etc.)
            avg_price (float): Average execution price
        """
        trades = self._load_trades()
        
        trade = {
            "id": len(trades) + 1,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "signal": signal,
            "price": price,
            "quantity": quantity,
            "order_id": str(order_id),
            "status": status,
            "avg_price": avg_price or price
        }
        
        trades.append(trade)
        self._save_trades(trades)
        logger.info(f"Trade added to history - ID: {trade['id']}, Signal: {signal}, Price: {price}")
        
        return trade
    
    def get_all_trades(self):
        """Get all trades"""
        return self._load_trades()
    
    def get_latest_n_trades(self, n=20):
        """Get latest N trades (for API response)"""
        trades = self._load_trades()
        return trades[-n:] if len(trades) > 0 else []
    
    def get_trade_summary(self):
        """Get summary statistics"""
        trades = self._load_trades()
        if not trades:
            return {"total": 0, "buys": 0, "sells": 0}
        
        buys = [t for t in trades if t['signal'] == 'buy']
        sells = [t for t in trades if t['signal'] == 'sell']
        
        return {
            "total": len(trades),
            "buys": len(buys),
            "sells": len(sells),
            "latest_trade_time": trades[-1]['timestamp'] if trades else None
        }

# Create global instance
trade_history = TradeHistory()
