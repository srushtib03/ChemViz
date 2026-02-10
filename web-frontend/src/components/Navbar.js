import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, FlaskConical, History, Atom } from 'lucide-react';

function Navbar() {
  return (
    <nav className="sidebar">
      <div className="logo">
        <Atom size={28} />
        <span>ChemViz AI</span>
      </div>
      
      <div className="nav-links">
        <NavLink to="/" className={({ isActive }) => isActive ? 'nav-item active' : 'nav-item'}>
          <LayoutDashboard size={20} /> Dashboard
        </NavLink>
        <NavLink to="/upload" className={({ isActive }) => isActive ? 'nav-item active' : 'nav-item'}>
          <FlaskConical size={20} /> Lab Analysis
        </NavLink>
        <NavLink to="/history" className={({ isActive }) => isActive ? 'nav-item active' : 'nav-item'}>
          <History size={20} /> Archives
        </NavLink>
      </div>
    </nav>
  );
}
export default Navbar;