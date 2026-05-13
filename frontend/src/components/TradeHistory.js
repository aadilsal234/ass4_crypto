import React from 'react';

const TradeHistory = ({ trades, loading }) => {
  return (
    <div className="card trade-history-card">
      <div className="card-title">Trade History</div>
      <div className="card-content">
        {loading ? (
          <div className="loading">Loading...</div>
        ) : trades && trades.length > 0 ? (
          <table className="trades-table">
            <thead>
              <tr>
                <th>Time</th>
                <th>Signal</th>
                <th>Price</th>
                <th>Avg Price</th>
                <th>Qty</th>
                <th>Status</th>
                <th>Order ID</th>
              </tr>
            </thead>
            <tbody>
              {trades.map((trade, idx) => (
                <tr key={idx} className={`trade-row ${trade.signal}`}>
                  <td>{new Date(trade.timestamp).toLocaleTimeString()}</td>
                  <td className={`signal-${trade.signal}`}>
                    <strong>{trade.signal.toUpperCase()}</strong>
                  </td>
                  <td>${trade.price.toFixed(2)}</td>
                  <td>${trade.avg_price.toFixed(2)}</td>
                  <td>{trade.quantity.toFixed(6)}</td>
                  <td>
                    <span className={`status-badge ${trade.status}`}>
                      {trade.status}
                    </span>
                  </td>
                  <td style={{ fontSize: '0.85em' }}>{trade.order_id}</td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <div className="no-data">No trades executed yet</div>
        )}
      </div>
    </div>
  );
};

export default TradeHistory;
