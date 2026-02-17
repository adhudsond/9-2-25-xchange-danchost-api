// src/pages/Customers.jsx
import React, { useState, useEffect } from 'react';
import CustomerTable from '../components/customers/CustomerTable';
import CustomerForm from '../components/customers/CustomerForm';
import Modal from '../components/common/Modal';
import customerService from '../services/customerService';
import { useAlert } from '../context/AlertContext';
import '../styles/Page.css';

const Customers = () => {
    const [customers, setCustomers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [editingCustomer, setEditingCustomer] = useState(null);
    const { showAlert } = useAlert();

    useEffect(() => {
        loadCustomers();
    }, []);

    const loadCustomers = async () => {
        setLoading(true);
        try {
            const data = await customerService.getAllCustomers();
            setCustomers(data);
        } catch (error) {
            showAlert('Error loading customers', 'error');
            console.error('Error loading customers:', error);
        } finally {
            setLoading(false);
        }
    };

    const handleAddCustomer = () => {
        setEditingCustomer(null);
        setIsModalOpen(true);
    };

    const handleEditCustomer = (customer) => {
        setEditingCustomer(customer);
        setIsModalOpen(true);
    };

    const handleDeleteCustomer = async (id) => {
        if (!window.confirm('Are you sure you want to delete this customer?')) {
            return;
        }

        try {
            await customerService.deleteCustomer(id);
            showAlert('Customer deleted successfully!', 'success');
            loadCustomers();
        } catch (error) {
            showAlert(
                error.response?.data?.detail || 'Error deleting customer',
                'error'
            );
            console.error('Error deleting customer:', error);
        }
    };

    const handleSubmit = async (formData) => {
        try {
            if (editingCustomer) {
                await customerService.updateCustomer(editingCustomer.id, formData);
                showAlert('Customer updated successfully!', 'success');
            } else {
                await customerService.createCustomer(formData);
                showAlert('Customer created successfully!', 'success');
            }
            setIsModalOpen(false);
            setEditingCustomer(null);
            loadCustomers();
        } catch (error) {
            if (error.response?.data) {
                showAlert('Please fix the errors in the form.', 'error');
            } else {
                showAlert('An error occurred while saving the customer.', 'error');
            }
            console.error('Error saving customer:', error);
        }
    };

    const handleCloseModal = () => {
        setIsModalOpen(false);
        setEditingCustomer(null);
    };

    return (
        <div className="domain-section">
            <div className="domain-header">
                <h2>Customers</h2>
                <button className="btn btn-primary" onClick={handleAddCustomer}>
                    + Add Customer
                </button>
            </div>

            <CustomerTable
                customers={customers}
                onEdit={handleEditCustomer}
                onDelete={handleDeleteCustomer}
                loading={loading}
            />

            <Modal
                isOpen={isModalOpen}
                onClose={handleCloseModal}
                title={editingCustomer ? 'Edit Customer' : 'Add Customer'}
            >
                <CustomerForm
                    customer={editingCustomer}
                    onSubmit={handleSubmit}
                    onCancel={handleCloseModal}
                />
            </Modal>
        </div>
    );
};

export default Customers;