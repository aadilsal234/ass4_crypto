from binance_client import client
from trade_history import trade_history
from logger import logger, log_error, log_trade
import config

class TradeExecutor:
    """Handle trade execution logic"""
    
    @staticmethod
    def execute_trade(signal, price, symbol):
        """
        Execute a trade based on signal
        Args:
            signal (str): 'buy' or 'sell'
            price (float): Signal price from TradingView
            symbol (str): Trading pair (e.g., 'BTCUSDT')
        Returns: dict with execution result
        """
        
        # Validate signal
        if signal not in ['buy', 'sell']:
            log_error(f"Invalid signal: {signal}")
            return {"success": False, "error": "Invalid signal type"}
        
        try:
            # Check balance
            balance = client.get_account_balance()
            logger.info(f"Checking balance for {signal} order. Current USDT: {balance}")
            
            if signal == 'buy':
                return TradeExecutor._execute_buy(price, balance, symbol)
            else:
                return TradeExecutor._execute_sell(price, balance, symbol)
                
        except Exception as e:
            log_error(f"Trade execution failed: {e}")
            return {"success": False, "error": str(e)}
    
    @staticmethod
    def _execute_buy(price, balance, symbol):
        """Execute buy order"""
        # Calculate if we have enough balance
        required_usdt = config.TRADE_QUANTITY * price
        
        if balance < required_usdt:
            error_msg = f"Insufficient balance. Need: {required_usdt} USDT, Have: {balance} USDT"
            log_error(error_msg)
            # Log simulated trade anyway for demonstration
            trade = trade_history.add_trade(
                signal='buy',
                price=price,
                order_id='SIM_' + str(int(__import__('time').time())),
                quantity=config.TRADE_QUANTITY,
                status='simulated',
                avg_price=price
            )
            return {"success": False, "error": error_msg, "trade": trade}
        
        # Place market buy order
        order_result = client.place_market_buy(symbol, config.TRADE_QUANTITY)
        
        if order_result:
            # Log trade to history
            trade = trade_history.add_trade(
                signal='buy',
                price=price,
                order_id=order_result['order_id'],
                quantity=order_result['executed_qty'],
                status=order_result['status'],
                avg_price=order_result['avg_price']
            )
            log_trade('BUY', order_result['order_id'], order_result['status'], 
                     order_result['executed_qty'], order_result['avg_price'])
            return {"success": True, "trade": trade}
        else:
            # Log simulated trade on failure
            trade = trade_history.add_trade(
                signal='buy',
                price=price,
                order_id='FAILED_' + str(int(__import__('time').time())),
                quantity=config.TRADE_QUANTITY,
                status='failed',
                avg_price=price
            )
            return {"success": False, "error": "Failed to place order", "trade": trade}
    
    @staticmethod
    def _execute_sell(price, balance, symbol):
        """Execute sell order"""
        # For sell, we need to check if we have BTC to sell
        # For simplicity in demo, we'll attempt to sell the configured quantity
        
        # Place market sell order
        order_result = client.place_market_sell(symbol, config.TRADE_QUANTITY)
        
        if order_result:
            # Log trade to history
            trade = trade_history.add_trade(
                signal='sell',
                price=price,
                order_id=order_result['order_id'],
                quantity=order_result['executed_qty'],
                status=order_result['status'],
                avg_price=order_result['avg_price']
            )
            log_trade('SELL', order_result['order_id'], order_result['status'], 
                     order_result['executed_qty'], order_result['avg_price'])
            return {"success": True, "trade": trade}
        else:
            # Log simulated trade on failure
            trade = trade_history.add_trade(
                signal='sell',
                price=price,
                order_id='FAILED_' + str(int(__import__('time').time())),
                quantity=config.TRADE_QUANTITY,
                status='failed',
                avg_price=price
            )
            return {"success": False, "error": "Failed to place order", "trade": trade}

# Create global instance
trade_executor = TradeExecutor()
