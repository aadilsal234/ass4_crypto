from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import config
from logger import logger, log_signal, log_error
from trade_executor import trade_executor
from trade_history import trade_history
from binance_client import client

# Initialize FastAPI app
app = FastAPI(
    title="Crypto Trading Bot API",
    description="Webhook receiver for TradingView alerts with Binance Testnet integration",
    version="1.0.0"
)

# Add CORS middleware to allow React frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === Pydantic Models ===
class WebhookAlert(BaseModel):
    signal: str  # 'buy' or 'sell'
    price: float
    timestamp: str
    symbol: str = "BTCUSDT"

class TradeResponse(BaseModel):
    id: int
    timestamp: str
    signal: str
    price: float
    quantity: float
    order_id: str
    status: str
    avg_price: float

class BalanceResponse(BaseModel):
    usdt_balance: float
    timestamp: str

# === Endpoints ===

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Crypto Trading Bot API",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/webhook")
async def receive_webhook(alert: WebhookAlert, background_tasks: BackgroundTasks):
    """
    Receive TradingView webhook alerts and queue trade execution
    
    Expected JSON from TradingView:
    {
        "signal": "buy",
        "price": 42500.50,
        "timestamp": "2025-12-10T14:30:00Z",
        "symbol": "BTCUSDT"
    }
    """
    try:
        # Log the incoming signal
        log_signal(alert.signal, alert.price, alert.timestamp, alert.symbol)
        
        # Queue trade execution in background (don't block webhook response)
        background_tasks.add_task(
            _execute_trade_background,
            alert.signal,
            alert.price,
            alert.symbol
        )
        
        # Return immediately with 200 OK
        return {
            "status": "success",
            "message": "Signal received and queued for execution",
            "signal": alert.signal,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    
    except Exception as e:
        log_error(f"Webhook error: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/trades")
async def get_trades(limit: int = 20):
    """Fetch latest trades for dashboard"""
    try:
        trades = trade_history.get_latest_n_trades(limit)
        return {
            "trades": trades,
            "count": len(trades),
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    except Exception as e:
        log_error(f"Failed to fetch trades: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch trades")

@app.get("/balance")
async def get_balance():
    """Fetch current account balance"""
    try:
        balance = client.get_account_balance()
        return {
            "usdt_balance": balance,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    except Exception as e:
        log_error(f"Failed to fetch balance: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch balance")

@app.get("/summary")
async def get_summary():
    """Get trading summary"""
    try:
        summary = trade_history.get_trade_summary()
        balance = client.get_account_balance()
        return {
            "trades": summary,
            "balance": balance,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    except Exception as e:
        log_error(f"Failed to fetch summary: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch summary")

# === Background Tasks ===

async def _execute_trade_background(signal: str, price: float, symbol: str):
    """Background task to execute trade without blocking webhook response"""
    try:
        logger.info(f"Executing background trade - Signal: {signal}, Price: {price}")
        result = trade_executor.execute_trade(signal, price, symbol)
        
        if result['success']:
            logger.info(f"Trade executed successfully: {result['trade']}")
        else:
            logger.warning(f"Trade execution warning: {result.get('error', 'Unknown error')}")
    
    except Exception as e:
        log_error(f"Background trade execution failed: {e}")

# === Root Endpoint ===

@app.get("/")
async def root():
    """Root endpoint with API documentation"""
    return {
        "name": "Crypto Trading Bot API",
        "version": "1.0.0",
        "endpoints": {
            "health": "GET /health",
            "webhook": "POST /webhook",
            "trades": "GET /trades?limit=20",
            "balance": "GET /balance",
            "summary": "GET /summary"
        },
        "docs": "http://localhost:8000/docs",
        "redoc": "http://localhost:8000/redoc"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=config.HOST,
        port=config.PORT
    )
