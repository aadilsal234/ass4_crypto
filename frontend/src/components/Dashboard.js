import React from 'react';
import AccountBalance from './AccountBalance';
import RecentSignals from './RecentSignals';
import TradeHistory from './TradeHistory';

const Dashboard = ({ balance, trades, loading, error }) => {
  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>🤖 Crypto Trading Bot Dashboard</h1>
        <p>Real-time monitoring of TradingView alerts and Binance Testnet trades</p>
      </div>

      {error && (
        <div className="error-banner">
          <strong>Error:</strong> {error}
        </div>
      )}

      <div className="dashboard-grid">
        <div className="top-row">
          <AccountBalance balance={balance} loading={loading} />
          <RecentSignals trades={trades} loading={loading} />
        </div>

        <div className="full-width">
          <TradeHistory trades={trades} loading={loading} />
        </div>
      </div>

      <div className="dashboard-footer">
        <p>Last updated: {new Date().toLocaleTimeString()}</p>
        <p>Auto-refreshing every 5 seconds...</p>
      </div>
    </div>
  );
};

export default Dashboard;
