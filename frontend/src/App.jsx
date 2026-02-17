// src/App.jsx
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AlertProvider } from './context/AlertContext';
import Header from './components/layout/Header';
import Navigation from './components/layout/Navigation';
import Alert from './components/common/Alert';
import Dashboard from './pages/Dashboard';
import Customers from './pages/Customers';
import Products from './pages/Products';
import { Drinks, Ingredients, Vendors, Purchases } from './pages/Products';
import './App.css';

function App() {
  return (
    <AlertProvider>
      <Router>
        <div className="app">
          <Header />
          <Navigation />
          <div className="container">
            <Alert />
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/customers" element={<Customers />} />
              <Route path="/products" element={<Products />} />
              <Route path="/drinks" element={<Drinks />} />
              <Route path="/ingredients" element={<Ingredients />} />
              <Route path="/vendors" element={<Vendors />} />
              <Route path="/purchases" element={<Purchases />} />
            </Routes>
          </div>
        </div>
      </Router>
    </AlertProvider>
  );
}

export default App;