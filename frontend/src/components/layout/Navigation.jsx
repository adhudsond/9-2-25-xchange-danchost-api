// src/components/layout/Navigation.jsx
import React from 'react';
import { NavLink } from 'react-router-dom';
import '../../styles/Navigation.css';

const Navigation = () => {
    const navItems = [
        { path: '/', label: 'Dashboard' },
        { path: '/customers', label: 'Customers' },
        { path: '/products', label: 'Products' },
        { path: '/drinks', label: 'Drinks' },
        { path: '/ingredients', label: 'Ingredients' },
        { path: '/vendors', label: 'Vendors' },
        { path: '/purchases', label: 'Purchases' },
    ];

    return (
        <nav className="nav">
            <div className="nav-content">
                {navItems.map((item) => (
                    <NavLink
                        key={item.path}
                        to={item.path}
                        className={({ isActive }) => (isActive ? 'active' : '')}
                    >
                        {item.label}
                    </NavLink>
                ))}
            </div>
        </nav>
    );
};

export default Navigation;