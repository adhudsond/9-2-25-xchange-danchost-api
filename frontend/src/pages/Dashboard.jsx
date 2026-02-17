// src/pages/Dashboard.jsx
import React, { useState, useEffect } from 'react';
import customerService from '../services/customerService';
import '../styles/Dashboard.css';

const Dashboard = () => {
    const [stats, setStats] = useState({
        totalCustomers: 0,
        activeCustomers: 0,
        totalProducts: 0,
        totalPurchases: 0,
    });

    useEffect(() => {
        loadDashboardStats();
    }, []);

    const loadDashboardStats = async () => {
        try {
            const customers = await customerService.getAllCustomers();
            setStats({
                totalCustomers: customers.length,
                activeCustomers: customers.filter((c) => c.active).length,
                totalProducts: 0,
                totalPurchases: 0,
            });
        } catch (error) {
            console.error('Error loading dashboard stats:', error);
        }
    };

    return (
        <div className="stats-grid">
            <div className="stat-card">
                <h3>Total Customers</h3>
                <div className="stat-value">{stats.totalCustomers}</div>
            </div>
            <div className="stat-card">
                <h3>Active Customers</h3>
                <div className="stat-value">{stats.activeCustomers}</div>
            </div>
            <div className="stat-card">
                <h3>Total Products</h3>
                <div className="stat-value">{stats.totalProducts}</div>
            </div>
            <div className="stat-card">
                <h3>Total Purchases</h3>
                <div className="stat-value">{stats.totalPurchases}</div>
            </div>
        </div>
    );
};

export default Dashboard;