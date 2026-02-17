// src/components/common/Alert.jsx
import React from 'react';
import { useAlert } from '../../context/AlertContext';
import '../../styles/Alert.css';

const Alert = () => {
    const { alert, hideAlert } = useAlert();

    if (!alert.show) return null;

    return (
        <div className={`alert alert-${alert.type} show`}>
            {alert.message}
            <button className="alert-close" onClick={hideAlert}>
                ×
            </button>
        </div>
    );
};

export default Alert;