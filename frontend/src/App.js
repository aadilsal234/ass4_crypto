import React, { useEffect, useState } from 'react';
import Dashboard from './components/Dashboard';
import { fetchBalance, fetchHealth, fetchTrades } from './services/api';
import './App.css';

function App() {
  const [balance, setBalance] = useState(0);
  const [trades, setTrades] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadData = async () => {
    try {
      setLoading(true);

      await fetchHealth();

      const [tradesData, balanceData] = await Promise.all([
        fetchTrades(20),
        fetchBalance(),
      ]);

      setTrades(tradesData.trades || []);
      setBalance(balanceData.usdt_balance || 0);
      setError(null);
    } catch (err) {
      console.error('Error loading data:', err);
      setError('Failed to connect to bot server. Make sure FastAPI is running on localhost:8000');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  useEffect(() => {
    const interval = setInterval(loadData, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="App">
      <Dashboard
        balance={balance}
        trades={trades}
        loading={loading}
        error={error}
      />
    </div>
  );
}

export default App;
