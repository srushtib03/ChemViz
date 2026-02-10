import React from 'react';
import { FileText, Activity, AlertTriangle } from 'lucide-react';

function History({ history }) {
  return (
    <div className="card">
      <h2>🗄️ Analysis Archive (Last 5)</h2>
      <div style={{marginTop: '20px'}}>
          {history.length === 0 && <p style={{color: '#8892b0'}}>No archives found.</p>}
          
          {history.map(h => (
            <div key={h.id} style={{
                padding: '20px', 
                borderBottom: '1px solid rgba(100,255,218,0.1)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'space-between',
                transition: 'background 0.3s'
            }}>
              <div style={{display: 'flex', gap: '15px', alignItems: 'center'}}>
                 <div style={{background: 'rgba(100, 255, 218, 0.1)', padding: '10px', borderRadius: '8px'}}>
                    <FileText color="#64ffda" />
                 </div>
                 <div>
                    <div style={{fontWeight: 'bold', color: '#ccd6f6'}}>Analysis Run #{h.id}</div>
                    <div style={{fontSize: '0.8rem', color: '#8892b0'}}>{new Date(h.uploaded_at).toLocaleString()}</div>
                 </div>
              </div>

              {/* MINI SUMMARY STATS */}
              <div style={{display: 'flex', gap: '30px'}}>
                 <div style={{textAlign: 'right'}}>
                    <div style={{fontSize: '0.8rem', color: '#8892b0', display: 'flex', alignItems: 'center', gap: '5px'}}>
                        <Activity size={12}/> Avg Pressure
                    </div>
                    <div style={{fontWeight: 'bold'}}>{h.summary_data.avg_pressure} Bar</div>
                 </div>
                 <div style={{textAlign: 'right'}}>
                    <div style={{fontSize: '0.8rem', color: '#8892b0', display: 'flex', alignItems: 'center', gap: '5px'}}>
                        <AlertTriangle size={12}/> Alerts
                    </div>
                    <div style={{fontWeight: 'bold', color: h.summary_data.alert_count > 0 ? '#f92672' : '#00ff9d'}}>
                        {h.summary_data.alert_count}
                    </div>
                 </div>
              </div>
            </div>
          ))}
      </div>
    </div>
  );
}
export default History;