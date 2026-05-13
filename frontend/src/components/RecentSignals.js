import React from 'react';

const RecentSignals = ({ trades, loading }) => {
  const latestTrade = trades && trades.length > 0 ? trades[trades.length - 1] : null;

  return (
    <div className="card signal-card">
      <div className="card-title">Latest Signal</div>
      <div className="card-content">
        {loading ? (
          <div className="loading">Loading...</div>
        ) : latestTrade ? (
          <>
            <div className={`signal-badge ${latestTrade.signal}`}>
              {latestTrade.signal.toUpperCase()}
            </div>
            <div className="signal-details">
              <div><strong>Price:</strong> ${latestTrade.price.toFixed(2)}</div>
              <div><strong>Time:</strong> {new Date(latestTrade.timestamp).toLocaleTimeString()}</div>
              <div><strong>Status:</strong> {latestTrade.status}</div>
            </div>
          </>
        ) : (
          <div className="no-data">No signals received yet</div>
        )}
      </div>
    </div>
  );
};

export default RecentSignals;
