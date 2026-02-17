import React from "react";
import "../styles/Page.css";

const Products = () => {
    return (
        <div className="domain-section">
            <div className="domain-header">
                <h2>Products</h2>
                <button className="btn btn-primary">+ Add Product</button>
            </div>
            <p className="text-center" style={{ padding: "2rem" }}>
                Products feature coming soon...
            </p>
        </div>
    );
};

export default Products;


// src/pages/Drinks.jsx
export const Drinks = () => {
    return (
        <div className="domain-section">
            <h2>Drinks</h2>
            <p className="text-center" style={{ padding: '2rem' }}>
                Drinks feature coming soon...
            </p>
        </div>
    );
};

// src/pages/Ingredients.jsx
export const Ingredients = () => {
    return (
        <div className="domain-section">
            <h2>Ingredients</h2>
            <p className="text-center" style={{ padding: '2rem' }}>
                Ingredients feature coming soon...
            </p>
        </div>
    );
};

// src/pages/Vendors.jsx
export const Vendors = () => {
    return (
        <div className="domain-section">
            <h2>Vendors</h2>
            <p className="text-center" style={{ padding: '2rem' }}>
                Vendors feature coming soon...
            </p>
        </div>
    );
};

// src/pages/Purchases.jsx
export const Purchases = () => {
    return (
        <div className="domain-section">
            <h2>Purchases</h2>
            <p className="text-center" style={{ padding: '2rem' }}>
                Purchases feature coming soon...
            </p>
        </div>
    );
};