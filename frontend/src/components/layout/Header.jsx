// src/components/layout/Header.jsx
import React from 'react';
import '../../styles/Header.css';

const Header = () => {
    return (
        <header className="header">
            <div className="header-content">
                <div className="logo">EXPRESSO</div>
                <div>Coffee Shop Management System</div>
            </div>
        </header>
    );
};

export default Header;