import React from 'react';
import { FaPaw, FaSearch, FaCog, FaUserCircle } from 'react-icons/fa';

const Header = () => {
  return (
    <header className="fixed top-0 left-64 right-0 h-16 bg-white shadow-sm z-10 flex items-center justify-between px-6">
      {/* Logo y Título */}
      <div className="flex items-center space-x-3">
        <FaPaw className="text-teal-primary text-xl" />
        <div>
          <h2 className="text-lg font-bold text-gray-800">Plan Maestro de Nutrición BARF</h2>
          <p className="text-xs text-gray-500">UI Template Dashboard</p>
        </div>
      </div>

      {/* Acciones */}
      <div className="flex items-center space-x-4">
        {/* Barra de búsqueda */}
        <div className="relative">
          <FaSearch className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" />
          <input
            type="text"
            placeholder="Search"
            className="pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-teal-primary focus:border-teal-primary outline-none"
          />
        </div>

        {/* Iconos */}
        <button className="p-2 text-gray-600 hover:text-teal-primary transition-colors">
          <FaCog className="text-xl" />
        </button>

        <button className="p-2 text-gray-600 hover:text-teal-primary transition-colors">
          <FaUserCircle className="text-2xl" />
        </button>
      </div>
    </header>
  );
};

export default Header;
