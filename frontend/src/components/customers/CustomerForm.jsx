// src/components/customers/CustomerForm.jsx
import React, { useState, useEffect } from 'react';
import '../../styles/Form.css';

const CustomerForm = ({ customer, onSubmit, onCancel }) => {
    const [formData, setFormData] = useState({
        first_name: '',
        last_name: '',
        email: '',
        phone_number: '',
        active: true,
    });

    const [errors, setErrors] = useState({});

    useEffect(() => {
        if (customer) {
            setFormData({
                first_name: customer.first_name || '',
                last_name: customer.last_name || '',
                email: customer.email || '',
                phone_number: customer.phone_number || '',
                active: customer.active ?? true,
            });
        }
    }, [customer]);

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setFormData({
            ...formData,
            [name]: type === 'checkbox' ? checked : value,
        });
        // Clear error for this field
        if (errors[name]) {
            setErrors({ ...errors, [name]: '' });
        }
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        setErrors({});

        const submitData = {
            ...formData,
            email: formData.email.trim() || null,
            first_name: formData.first_name.trim(),
            last_name: formData.last_name.trim(),
            phone_number: formData.phone_number.trim(),
        };

        onSubmit(submitData);
    };

    const handleFormErrors = (errorData) => {
        if (errorData.errors && Array.isArray(errorData.errors)) {
            const newErrors = {};
            errorData.errors.forEach((error) => {
                const field = error.part?.split('.')[1];
                if (field) {
                    newErrors[field] = error.msg;
                }
            });
            setErrors(newErrors);
        }
    };

    useEffect(() => {
        if (customer?.errors) {
            handleFormErrors(customer.errors);
        }
    }, [customer?.errors]);

    return (
        <form onSubmit={handleSubmit}>
            <div className="form-group">
                <label htmlFor="first_name">First Name *</label>
                <input
                    type="text"
                    id="first_name"
                    name="first_name"
                    value={formData.first_name}
                    onChange={handleChange}
                    required
                    maxLength="50"
                />
                {errors.first_name && (
                    <div className="error-message">{errors.first_name}</div>
                )}
            </div>

            <div className="form-group">
                <label htmlFor="last_name">Last Name *</label>
                <input
                    type="text"
                    id="last_name"
                    name="last_name"
                    value={formData.last_name}
                    onChange={handleChange}
                    required
                    maxLength="50"
                />
                {errors.last_name && (
                    <div className="error-message">{errors.last_name}</div>
                )}
            </div>

            <div className="form-group">
                <label htmlFor="email">Email</label>
                <input
                    type="email"
                    id="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    maxLength="100"
                />
                {errors.email && <div className="error-message">{errors.email}</div>}
            </div>

            <div className="form-group">
                <label htmlFor="phone_number">Phone Number *</label>
                <input
                    type="tel"
                    id="phone_number"
                    name="phone_number"
                    value={formData.phone_number}
                    onChange={handleChange}
                    required
                    pattern="[0-9]{10}"
                    maxLength="10"
                    placeholder="1234567890"
                />
                <small style={{ color: 'var(--text-light)' }}>
                    10 digits, no spaces or dashes
                </small>
                {errors.phone_number && (
                    <div className="error-message">{errors.phone_number}</div>
                )}
            </div>

            <div className="form-group">
                <div className="checkbox-wrapper">
                    <input
                        type="checkbox"
                        id="active"
                        name="active"
                        checked={formData.active}
                        onChange={handleChange}
                    />
                    <label htmlFor="active" style={{ marginBottom: 0 }}>
                        Active
                    </label>
                </div>
            </div>

            <div className="form-group mt-2">
                <button type="submit" className="btn btn-success">
                    {customer ? 'Update Customer' : 'Save Customer'}
                </button>
                <button type="button" className="btn btn-secondary" onClick={onCancel}>
                    Cancel
                </button>
            </div>
        </form>
    );
};

export default CustomerForm;