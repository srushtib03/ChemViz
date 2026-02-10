import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import axios from 'axios';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import Upload from './pages/Upload';
import History from './pages/History';
import './App.css';
import 'chart.js/auto';

// Admin Credentials
const AUTH = { auth: { username: 'admin', password: 'admin123' } };

function App() {
  const [stats, setStats] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleUpload = async (event) => {
    // Handle both Drag-Drop (files list) and Click (event.target.files)
    const file = event.target.files ? event.target.files[0] : null;
    
    if (!file) {
      alert("No file selected!");
      return;
    }
    
    setLoading(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const res = await axios.post('http://127.0.0.1:8000/api/upload/', formData, AUTH);
      setStats(res.data);
      fetchHistory();
    } catch (err) {
      console.error("Full Error Details:", err);
      
      if (err.response) {
        // Server responded with an error (400, 403, 500)
        const errorMsg = err.response.data.error || JSON.stringify(err.response.data);
        alert(`❌ Upload Failed!\nServer says: ${errorMsg}\nStatus: ${err.response.status}`);
      } else if (err.request) {
        // Server is likely OFF
        alert("❌ Network Error!\nIs the Backend running on port 8000?");
      } else {
        alert(`❌ Error: ${err.message}`);
      }
    }
    setLoading(false);
  };

  const fetchHistory = async () => {
    try {
      const res = await axios.get('http://127.0.0.1:8000/api/history/', AUTH);
      setHistory(res.data);
    } catch (err) { 
      console.error("History fetch failed:", err); 
    }
  };

  useEffect(() => { fetchHistory(); }, []);

  return (
    <Router>
      <div className="app-layout">
        <Navbar />
        <div className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard stats={stats} />} />
            <Route path="/upload" element={<Upload onUpload={handleUpload} loading={loading} stats={stats} />} />
            <Route path="/history" element={<History history={history} />} />
          </Routes>
        </div>
      </div>
    </Router>
  );
}
export default App;