import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { UploadCloud, Atom, Info } from 'lucide-react';

function Upload({ onUpload, loading, stats }) {
  const [dragActive, setDragActive] = useState(false);

  // 1. Handle Drag Events
  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  // 2. Handle Drop Event
  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    // Check if files exist
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      // Create a fake event object so App.js understands it
      const fakeEvent = {
        target: {
          files: e.dataTransfer.files
        }
      };
      onUpload(fakeEvent);
    }
  };

  // 3. Handle Manual Click
  const handleClick = (e) => {
    const files = e.target.files;
    if (files && files[0]) {
      onUpload(e);
    }
  };

  return (
    <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="page-container">
      <h1>🧬 Sample Ingestion</h1>
      
      {/* UPLOAD BOX */}
      <div 
        className={`upload-zone ${dragActive ? 'drag-active' : ''}`}
        onDragEnter={handleDrag} 
        onDragLeave={handleDrag} 
        onDragOver={handleDrag} 
        onDrop={handleDrop}
        style={{border: dragActive ? '2px solid #64ffda' : '2px dashed #8892b0', background: dragActive ? 'rgba(100,255,218,0.1)' : 'transparent'}}
      >
        <UploadCloud size={64} color="#64ffda" />
        <h3>Drag & Drop CSV Sample</h3>
        <p style={{margin: '10px 0'}}>or</p>
        
        {/* Hidden Input for Click */}
        <label className="custom-file-upload">
            <input 
              type="file" 
              style={{display:'none'}} 
              onChange={handleClick} 
              accept=".csv" 
            />
            <span style={{
              background: '#64ffda', 
              color: '#0a192f', 
              padding: '10px 20px', 
              borderRadius: '5px', 
              fontWeight: 'bold', 
              cursor: 'pointer'
            }}>
              Browse Files
            </span>
        </label>
      </div>

      {loading && <h3 style={{color: '#64ffda', marginTop: '20px'}}>⚗️ Analyzing Data... Please wait.</h3>}

      {/* RESULTS DISPLAY */}
      {stats && (
        <div style={{marginTop: '40px'}}>
           <div className="card" style={{borderLeft: '4px solid #64ffda', padding: '20px', marginBottom: '20px'}}>
              <h3 style={{display:'flex', alignItems:'center', gap:'10px', marginTop: 0}}>
                 <Atom /> AI Insight
              </h3>
              <p style={{fontSize: '1.1rem', color: '#e6f1ff'}}>{stats.ai_insight}</p>
              <div style={{fontSize: '0.8rem', color: '#8892b0', marginTop: '10px', display: 'flex', alignItems: 'center', gap: '5px'}}>
                 <Info size={14}/> Risk Criteria: Pressure > 10.0 Bar OR Temperature > 100°C.
              </div>
           </div>

           <div className="card">
              <h3>🧪 Equipment Health Matrix</h3>
              <table style={{width: '100%', borderCollapse: 'collapse', marginTop: '10px'}}>
                 <thead>
                    <tr style={{textAlign:'left', borderBottom: '1px solid #233554', color: '#8892b0'}}>
                       <th style={{padding: '10px'}}>Equipment</th>
                       <th>Type</th>
                       <th>Pressure</th>
                       <th>Cause</th>
                       <th>Status</th>
                    </tr>
                 </thead>
                 <tbody>
                    {stats.equipment_list.map((item) => (
                       <tr key={item.id} style={{borderBottom: '1px solid #112240'}}>
                          <td style={{padding: '15px 10px'}}>{item.name}</td>
                          <td>{item.type}</td>
                          <td>{item.pressure}</td>
                          <td style={{color: '#f92672'}}>{item.primary_cause || '-'}</td>
                          <td>
                             <span className={`badge badge-${item.status}`} style={{
                               padding: '5px 10px', borderRadius: '15px', 
                               background: item.status === 'Optimal' ? 'rgba(0,255,157,0.1)' : 'rgba(249,38,114,0.1)',
                               color: item.status === 'Optimal' ? '#00ff9d' : '#f92672'
                             }}>
                               {item.status}
                             </span>
                          </td>
                       </tr>
                    ))}
                 </tbody>
              </table>
           </div>
        </div>
      )}
    </motion.div>
  );
}
export default Upload;