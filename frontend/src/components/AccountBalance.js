import React from 'react';

const AccountBalance = ({ balance, loading }) => {
  return (
    <div className="card balance-card">
      <div className="card-title">Account Balance</div>
      <div className="card-content">
        {loading ? (
          <div className="loading">Loading...</div>
        ) : (
          <>
            <div className="balance-amount">${balance.toFixed(2)}</div>
            <div className="balance-currency">USDT</div>
          </>
        )}
      </div>
    </div>
  );
};

export default AccountBalance;
