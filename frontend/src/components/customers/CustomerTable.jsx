// src/components/customers/CustomerTable.jsx
import React from 'react';
import '../../styles/Table.css';

const CustomerTable = ({ customers, onEdit, onDelete, loading }) => {
    if (loading) {
        return (
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Status</th>
                        <th>Lifetime Spent</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td colSpan="7" className="loading">
                            Loading customers...
                        </td>
                    </tr>
                </tbody>
            </table>
        );
    }

    if (customers.length === 0) {
        return (
            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Status</th>
                        <th>Lifetime Spent</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td colSpan="7" className="text-center">
                            No customers found
                        </td>
                    </tr>
                </tbody>
            </table>
        );
    }

    return (
        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Status</th>
                    <th>Lifetime Spent</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {customers.map((customer) => (
                    <tr key={customer.id}>
                        <td>{customer.id}</td>
                        <td>
                            {customer.first_name} {customer.last_name}
                        </td>
                        <td>{customer.email || 'N/A'}</td>
                        <td>{customer.phone_number}</td>
                        <td>
                            <span
                                className={`status-badge ${customer.active ? 'status-active' : 'status-inactive'
                                    }`}
                            >
                                {customer.active ? 'Active' : 'Inactive'}
                            </span>
                        </td>
                        <td>${parseFloat(customer.lifetime_spent || 0).toFixed(2)}</td>
                        <td className="actions">
                            <button
                                className="btn btn-sm btn-secondary"
                                onClick={() => onEdit(customer)}
                            >
                                Edit
                            </button>
                            <button
                                className="btn btn-sm btn-danger"
                                onClick={() => onDelete(customer.id)}
                            >
                                Delete
                            </button>
                        </td>
                    </tr>
                ))}
            </tbody>
        </table>
    );
};

export default CustomerTable;