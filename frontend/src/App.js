// frontend/src/App.js
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';

// 🚨 Importamos los componentes con la nueva extensión .jsx
import HomePage from './pages/HomePage.jsx';
import LoginPage from './pages/LoginPage.jsx';
import DashboardPage from './pages/DashboardPage.jsx';
import PrivateRoute from './components/PrivateRoute.jsx';

function App() {
    return (
        <Router>
            <Routes>
                {/* Ruta de entrada (Pública) */}
                <Route path="/" element={<HomePage />} />
                
                {/* Ruta de Login (Pública) */}
                <Route path="/login" element={<LoginPage />} />
                
                {/* Rutas Protegidas: Usan PrivateRoute */}
                <Route element={<PrivateRoute />}>
                    <Route path="/dashboard" element={<DashboardPage />} />
                </Route>

                {/* Ruta de 404 */}
                <Route path="*" element={<h1 style={{marginTop: '100px'}}>404 - Página no encontrada</h1>} />
            </Routes>
        </Router>
    );
}

export default App;