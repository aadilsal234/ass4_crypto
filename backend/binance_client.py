from binance.client import Client
from binance.exceptions import BinanceAPIException
import config
from logger import logger, log_error

class BinanceClient:
    def __init__(self):
        """Initialize Binance Testnet client"""
        self.client = Client(
            api_key=config.BINANCE_API_KEY,
            api_secret=config.BINANCE_API_SECRET,
            testnet=config.BINANCE_TESTNET
        )
        
    def get_account_balance(self):
        """
        Fetch current USDT balance from testnet account
        Returns: float (USDT balance)
        """
        try:
            account = self.client.get_account()
            # Find USDT balance
            for asset in account['balances']:
                if asset['asset'] == 'USDT':
                    return float(asset['free'])
            log_error("USDT not found in account balances")
            return 0.0
        except BinanceAPIException as e:
            log_error(f"Failed to fetch balance: {e}")
            return 0.0
        except Exception as e:
            log_error(f"Unexpected error fetching balance: {e}")
            return 0.0

    def place_market_buy(self, symbol, quantity):
        """
        Place a market buy order
        Args:
            symbol (str): Trading pair (e.g., 'BTCUSDT')
            quantity (float): Amount to buy
        Returns: dict with order details or None if failed
        """
        try:
            order = self.client.order_market_buy(
                symbol=symbol,
                quantity=quantity
            )
            logger.info(f"BUY ORDER PLACED - Symbol: {symbol}, Qty: {quantity}, OrderID: {order['orderId']}")
            return {
                "order_id": order['orderId'],
                "symbol": symbol,
                "quantity": quantity,
                "status": order['status'],
                "executed_qty": float(order['executedQty']),
                "avg_price": self._calculate_avg_price(order.get('fills', []))
            }
        except BinanceAPIException as e:
            log_error(f"Failed to place buy order: {e}")
            return None
        except Exception as e:
            log_error(f"Unexpected error placing buy order: {e}")
            return None

    def place_market_sell(self, symbol, quantity):
        """
        Place a market sell order
        Args:
            symbol (str): Trading pair (e.g., 'BTCUSDT')
            quantity (float): Amount to sell
        Returns: dict with order details or None if failed
        """
        try:
            order = self.client.order_market_sell(
                symbol=symbol,
                quantity=quantity
            )
            logger.info(f"SELL ORDER PLACED - Symbol: {symbol}, Qty: {quantity}, OrderID: {order['orderId']}")
            return {
                "order_id": order['orderId'],
                "symbol": symbol,
                "quantity": quantity,
                "status": order['status'],
                "executed_qty": float(order['executedQty']),
                "avg_price": self._calculate_avg_price(order.get('fills', []))
            }
        except BinanceAPIException as e:
            log_error(f"Failed to place sell order: {e}")
            return None
        except Exception as e:
            log_error(f"Unexpected error placing sell order: {e}")
            return None

    def get_order_status(self, symbol, order_id):
        """
        Get status of a specific order
        Args:
            symbol (str): Trading pair
            order_id (int): Order ID from Binance
        Returns: dict with order details or None if failed
        """
        try:
            order = self.client.get_order(symbol=symbol, orderId=order_id)
            return {
                "order_id": order['orderId'],
                "status": order['status'],
                "executed_qty": float(order['executedQty']),
                "avg_price": self._calculate_avg_price(order.get('fills', []))
            }
        except BinanceAPIException as e:
            log_error(f"Failed to fetch order status: {e}")
            return None

    @staticmethod
    def _calculate_avg_price(fills):
        """Calculate average price from order fills"""
        if not fills:
            return 0.0
        total_price = sum(float(f['price']) * float(f['qty']) for f in fills)
        total_qty = sum(float(f['qty']) for f in fills)
        return total_price / total_qty if total_qty > 0 else 0.0

# Create global instance
client = BinanceClient()
