import React from 'react';
import { Navigate, Outlet } from 'react-router-dom';

const PrivateRoute = () => {
    // Verifica si el token existe
    const isAuthenticated = localStorage.getItem('access_token') !== null;
    
    // Si está autenticado, permite ver la ruta. Si no, redirige a /login.
    return isAuthenticated ? <Outlet /> : <Navigate to="/login" replace />;
};

export default PrivateRoute;