// frontend/src/pages/DashboardPage.jsx
import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';
import '../styles/DashboardPage.css';

const DashboardPage = () => {
    const [message, setMessage] = useState('Cargando datos protegidos...');
    const navigate = useNavigate();

    useEffect(() => {
        const fetchProtectedData = async () => {
            try {
                // Petición a la vista protegida de Django: /api/protected/
                const response = await api.get('protected/');
                setMessage(response.data.message);
            } catch (error) {
                // Si el token es inválido/expirado, cerramos sesión
                console.error('Acceso denegado:', error);
                handleLogout(); 
            }
        };

        fetchProtectedData();
    }, [navigate]);
    
    const handleLogout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        navigate('/login');
    };

    return (
        <div className="dashboard-container">
            <h1>Dashboard (Área administrativa)</h1>
            <p className="dashboard-message">{message}</p>
            <button onClick={handleLogout} className="logout-button">
                Cerrar Sesión
            </button>
        </div>
    );
};

export default DashboardPage;