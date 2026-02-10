import React from 'react';
import { Scatter, Doughnut } from 'react-chartjs-2';
import { motion } from 'framer-motion';
import { Activity, Thermometer, Database, AlertOctagon } from 'lucide-react';

function Dashboard({ stats }) {
  if (!stats) return <div className="card"><h3>Waiting for Data...</h3><p>Please upload a sample in the Lab Analysis tab.</p></div>;

  // Prepare Scatter Data (Correlation)
  const scatterData = {
    datasets: [{
      label: 'Equipment Units',
      data: stats.equipment_list.map(item => ({ x: item.pressure, y: item.temp })),
      backgroundColor: '#64ffda',
      pointRadius: 6,
      pointHoverRadius: 8
    }]
  };

  return (
    <motion.div initial={{opacity:0}} animate={{opacity:1}}>
      <h1>📊 Mission Control</h1>
      
      {/* KPI CARDS */}
      <div style={{display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '20px', marginBottom: '30px'}}>
         <div className="card">
            <h4 style={{display:'flex', gap:'8px'}}><Database size={18}/> Total Units</h4>
            <h2 style={{color: '#64ffda'}}>{stats.total_count}</h2>
         </div>
         <div className="card">
            <h4 style={{display:'flex', gap:'8px'}}><Activity size={18}/> Avg Pressure</h4>
            <h2 style={{color: '#f92672'}}>{stats.avg_pressure} Bar</h2>
         </div>
         <div className="card">
            <h4 style={{display:'flex', gap:'8px'}}><Thermometer size={18}/> Avg Temp</h4>
            <h2>{stats.avg_temp}°C</h2>
         </div>
         <div className="card">
            <h4 style={{display:'flex', gap:'8px'}}><AlertOctagon size={18}/> Quality Score</h4>
            <h2 style={{color: '#00ff9d'}}>{stats.quality_score}%</h2>
         </div>
      </div>

      <div style={{display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '20px'}}>
        <div className="card">
          <h3>Pressure vs Temperature Correlation</h3>
          <p style={{fontSize: '0.8rem', color: '#8892b0'}}>Scatter plot identifying high-stress outliers.</p>
          <div style={{ height: '300px' }}>
             <Scatter 
                data={scatterData}
                options={{ 
                    maintainAspectRatio: false,
                    scales: {
                        x: { title: {display: true, text: 'Pressure (Bar)', color: '#8892b0'}, ticks: { color: '#8892b0' } },
                        y: { title: {display: true, text: 'Temperature (°C)', color: '#8892b0'}, ticks: { color: '#8892b0' } }
                    },
                    plugins: { legend: { display: false } }
                }}
              />
          </div>
        </div>
        
        <div className="card">
           <h3>Equipment Types</h3>
           <div style={{ height: '300px', display: 'flex', justifyContent: 'center' }}>
             <Doughnut 
                data={{
                  labels: Object.keys(stats.type_distribution),
                  datasets: [{
                    data: Object.values(stats.type_distribution),
                    backgroundColor: ['#64ffda', '#f92672', '#00ff9d', '#8892b0'],
                    borderWidth: 0
                  }]
                }} 
                options={{ plugins: { legend: { position: 'bottom', labels: { color: '#ccd6f6' } } } }}
             />
           </div>
        </div>
      </div>
    </motion.div>
  );
}
export default Dashboard;