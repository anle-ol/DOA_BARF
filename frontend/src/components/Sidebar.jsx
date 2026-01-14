import React from 'react';
import { FaPaw, FaHome, FaBell } from 'react-icons/fa';

const Sidebar = () => {
  return (
    <div className="fixed left-0 top-0 h-full w-64 bg-white shadow-lg z-10">
      {/* Logo y Título */}
      <div className="p-6 border-b border-gray-200">
        <div className="flex items-center space-x-2">
          <FaPaw className="text-teal-primary text-2xl" />
          <h1 className="text-xl font-bold text-gray-800">Dieta BARF</h1>
        </div>
        <p className="text-sm text-gray-500 mt-1">Plan Nutricional</p>
      </div>

      {/* Navegación */}
      <nav className="mt-6">
        <div className="px-4">
          <a
            href="#"
            className="flex items-center space-x-3 px-4 py-3 bg-teal-50 text-teal-600 border-l-4 border-teal-primary rounded-r-lg"
          >
            <FaHome className="text-lg" />
            <span className="font-medium">Dashboard</span>
          </a>
        </div>

        <div className="px-4 mt-2">
          <a
            href="#"
            className="flex items-center space-x-3 px-4 py-3 text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
          >
            <FaBell className="text-lg" />
            <span>Notificaciones</span>
            <span className="ml-auto bg-teal-primary text-white text-xs px-2 py-1 rounded-full">8</span>
          </a>
        </div>
      </nav>

      {/* Botón Generar Nuevo Plan */}
      <div className="absolute bottom-6 left-0 right-0 px-4">
        <button className="w-full bg-teal-primary hover:bg-teal-dark text-white font-medium py-3 px-4 rounded-lg transition-colors flex items-center justify-center space-x-2">
          <span>+</span>
          <span>Generar Nuevo Plan</span>
        </button>
      </div>
    </div>
  );
};

export default Sidebar;
