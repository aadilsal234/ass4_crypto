# Crypto Trading Bot Report

## 1. Overview of Trading Strategy

This project uses a simple RSI + EMA crossover strategy with SMA confirmation. The goal is to generate clear buy and sell signals for demo trading on Binance Testnet.

Strategy rules:

- Buy when EMA(12) crosses above EMA(26), RSI(14) is below 30, and price is above SMA(50).
- Sell when EMA(12) crosses below EMA(26) or RSI(14) is above 70.

Why this strategy was chosen:

- EMA crossovers help detect trend changes early.
- RSI filters overbought and oversold conditions.
- SMA(50) reduces false signals during sideways movement.

This makes the strategy easy to explain, easy to test, and suitable for a class demo.

## 2. Explanation of Pine Script Logic

The Pine Script file is [pine_script_strategy.txt](pine_script_strategy.txt). It does three things:

1. Calculates indicators:
   - RSI(14)
   - EMA(12) and EMA(26)
   - SMA(50)

2. Detects signals:
   - Buy signal uses `ta.crossover(ema_12, ema_26)` plus RSI and SMA filters.
   - Sell signal uses `ta.crossunder(ema_12, ema_26)` or RSI overbought condition.

3. Sends webhook alerts:
   - The alert message is sent as JSON.
   - Example payload:
     ```json
     {"signal":"buy","price":42500.0,"timestamp":"2026-05-12T12:10:00Z","symbol":"BTCUSDT"}
     ```

The script also plots the EMAs, SMA, and buy/sell labels directly on the chart so the signals are visible during testing.

## 3. Webhook Workflow Diagram

Use this workflow in your report:

```text
TradingView Chart
   ↓
Pine Script signal triggers
   ↓
TradingView webhook alert
   ↓
ngrok public URL
   ↓
FastAPI /webhook endpoint
   ↓
Validate JSON payload
   ↓
Execute demo trade on Binance Testnet
   ↓
Save trade to data/trades.json
   ↓
React dashboard refreshes trade data
```

Cleaner diagram for the PDF:

```mermaid
flowchart TD
    A[TradingView Chart] --> B[Pine Script Signal]
    B --> C[TradingView Webhook Alert]
    C --> D[ngrok Public URL]
    D --> E[FastAPI /webhook]
    E --> F[Parse JSON]
    F --> G[Binance Testnet Trade]
    G --> H[data/trades.json]
    H --> I[React Dashboard]
```

## 4. Python Code Explanation

The Python backend is built with FastAPI and divided into small modules:

- [main.py](backend/main.py) receives webhook requests and exposes `/health`, `/trades`, and `/balance`.
- [trade_executor.py](backend/trade_executor.py) checks the signal and triggers buy/sell execution.
- [binance_client.py](backend/binance_client.py) handles Binance Testnet API calls.
- [trade_history.py](backend/trade_history.py) stores each trade locally in JSON format.
- [logger.py](backend/logger.py) writes webhook and trade logs.
- [config.py](backend/config.py) loads environment variables and strategy settings.

How the backend works:

1. TradingView sends a JSON payload to `/webhook`.
2. FastAPI validates the payload.
3. The trade is executed on Binance Testnet.
4. The result is saved to `backend/data/trades.json`.
5. The React frontend reads the latest data from the backend.

This structure keeps the code easy to follow and makes debugging simpler.

## 5. Screenshots

Include these screenshots in the report:

1. TradingView bot signals
2. Webhook logs
3. Testnet trade confirmations

### How to get each screenshot

#### A. TradingView Bot Signals
1. Open TradingView and load your chart.
2. Add the Pine Script strategy from [pine_script_strategy.txt](pine_script_strategy.txt).
3. Wait until a buy or sell label appears on the chart.
4. Take a screenshot of the chart showing the signal labels and indicator lines.

What the screenshot should show:

- Chart candles
- EMA and RSI/SMA indicators if visible
- Buy or sell label on the chart
- Strategy name in the top-left area if possible

#### B. Webhook Logs
1. Open `backend/logs/webhook.log` in your editor.
2. Find a line that shows `SIGNAL RECEIVED` or `TRADE EXECUTED`.
3. Take a screenshot of the log lines.

What the screenshot should show:

- Incoming signal text
- Timestamp
- Trade execution result

#### C. Testnet Trade Confirmations
1. Open `backend/data/trades.json`.
2. Show the latest trade entry with signal, price, order ID, status, and average price.
3. If possible, open Binance Testnet order history and show the same trade there.
4. Take a screenshot of both if you can.

What the screenshot should show:

- Signal type: buy or sell
- Order ID
- Filled status
- Quantity and average price

### Where to save screenshots

Save all screenshots in the `screenshots/` folder with clear names:

- `tradingview_signals.png`
![alt text](image-2.png)
- `webhook_logs.png`
![alt text](image.png)
- `trades_json.png`
![alt text](image-1.png)

## 6. Conclusion: Performance Summary + Improvements

The bot successfully demonstrates an end-to-end automated trading flow:

- TradingView generates a signal.
- The webhook reaches the FastAPI server through ngrok.
- The backend executes a demo trade on Binance Testnet.
- The trade is stored locally and displayed on the dashboard.

Performance summary:

- The system receives webhook alerts correctly.
- Demo trades are executed on the testnet.
- Trade history is saved locally in JSON.
- The dashboard updates and displays the latest information.

Possible improvements:

- Add stop-loss and take-profit logic.
- Add position sizing based on account balance.
- Store trades in a database instead of JSON.
- Use WebSockets for real-time updates instead of polling.
- Add more indicators to reduce false signals.

## Final Note

This project is for demo trading only. It uses Binance Testnet and does not place real trades.