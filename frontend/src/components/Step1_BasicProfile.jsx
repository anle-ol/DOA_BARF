import React, { useState, useEffect } from 'react';
import { FaDog, FaCat } from 'react-icons/fa';
import axios from 'axios';

const Step1_BasicProfile = ({ data, onChange, errors }) => {
  const [razas, setRazas] = useState([]);
  const [razasFiltradas, setRazasFiltradas] = useState([]);
  const [mostrarDropdown, setMostrarDropdown] = useState(false);

  useEffect(() => {
    // Cargar razas desde la API
    const cargarRazas = async () => {
      try {
        const response = await axios.get('http://localhost:8000/api/breeds', {
          params: { especie: data.especie || 'Canino' }
        });
        const razasList = data.especie === 'Felino' 
          ? response.data.razas || response.data.felino
          : response.data.razas || response.data.canino;
        setRazas(razasList);
        setRazasFiltradas(razasList);
      } catch (error) {
        console.error('Error cargando razas:', error);
        setRazas(['Mestizo']);
        setRazasFiltradas(['Mestizo']);
      }
    };
    
    if (data.especie) {
      cargarRazas();
    }
  }, [data.especie]);

  const handleRazaSearch = (e) => {
    const valor = e.target.value;
    onChange({ ...data, raza: valor });
    
    if (valor) {
      const filtradas = razas.filter(r => 
        r.toLowerCase().includes(valor.toLowerCase())
      );
      setRazasFiltradas(filtradas);
      setMostrarDropdown(true);
    } else {
      setRazasFiltradas(razas);
      setMostrarDropdown(false);
    }
  };

  const seleccionarRaza = (raza) => {
    onChange({ ...data, raza });
    setMostrarDropdown(false);
  };

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex items-center space-x-2 mb-6">
        <div className="bg-cream p-2 rounded-lg">
          <FaDog className="text-forest-green" />
        </div>
        <h2 className="text-xl font-bold text-gray-800">Perfil Básico</h2>
      </div>

      <div className="space-y-6">
        {/* Especie */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Especie *
          </label>
          <div className="grid grid-cols-2 gap-4">
            <button
              type="button"
              onClick={() => onChange({ ...data, especie: 'Canino' })}
              className={`p-4 border-2 rounded-lg transition-all ${
                data.especie === 'Canino'
                  ? 'border-forest-green bg-cream'
                  : 'border-gray-300 hover:border-forest-light'
              }`}
            >
              <FaDog className="text-3xl mx-auto mb-2 text-forest-green" />
              <span className="font-medium">Canino</span>
            </button>
            <button
              type="button"
              onClick={() => onChange({ ...data, especie: 'Felino' })}
              className={`p-4 border-2 rounded-lg transition-all ${
                data.especie === 'Felino'
                  ? 'border-forest-green bg-cream'
                  : 'border-gray-300 hover:border-forest-light'
              }`}
            >
              <FaCat className="text-3xl mx-auto mb-2 text-forest-green" />
              <span className="font-medium">Felino</span>
            </button>
          </div>
          {errors.especie && (
            <p className="text-red-500 text-sm mt-1">{errors.especie}</p>
          )}
        </div>

        {/* Nombre */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Nombre de la Mascota
          </label>
          <input
            type="text"
            value={data.nombre || ''}
            onChange={(e) => onChange({ ...data, nombre: e.target.value })}
            className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            placeholder="Ej: Max, Luna, etc."
          />
        </div>

        {/* Edad y Peso */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Edad (años) *
            </label>
            <input
              type="number"
              step="0.1"
              min="0"
              max="30"
              value={data.edad || ''}
              onChange={(e) => onChange({ ...data, edad: parseFloat(e.target.value) || 0 })}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            />
            {errors.edad && (
              <p className="text-red-500 text-sm mt-1">{errors.edad}</p>
            )}
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Peso (kg) *
            </label>
            <input
              type="number"
              step="0.1"
              min="0"
              max="100"
              value={data.peso_kg || ''}
              onChange={(e) => onChange({ ...data, peso_kg: parseFloat(e.target.value) || 0 })}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            />
            {errors.peso_kg && (
              <p className="text-red-500 text-sm mt-1">{errors.peso_kg}</p>
            )}
          </div>
        </div>

        {/* Raza */}
        <div className="relative">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Raza *
          </label>
          <input
            type="text"
            value={data.raza || ''}
            onChange={handleRazaSearch}
            onFocus={() => setMostrarDropdown(true)}
            className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            placeholder="Buscar o escribir raza..."
          />
          {mostrarDropdown && razasFiltradas.length > 0 && (
            <div className="absolute z-10 w-full mt-1 bg-white border border-gray-300 rounded-lg shadow-lg max-h-60 overflow-y-auto">
              {razasFiltradas.map((raza, idx) => (
                <button
                  key={idx}
                  type="button"
                  onClick={() => seleccionarRaza(raza)}
                  className="w-full text-left px-4 py-2 hover:bg-cream transition-colors"
                >
                  {raza}
                </button>
              ))}
            </div>
          )}
          {errors.raza && (
            <p className="text-red-500 text-sm mt-1">{errors.raza}</p>
          )}
        </div>

        {/* Sexo y Esterilizado */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Sexo *
            </label>
            <select
              value={data.sexo || ''}
              onChange={(e) => onChange({ ...data, sexo: e.target.value, estado_fisiologico: 'Ninguno' })}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            >
              <option value="">Seleccionar...</option>
              <option value="Macho">Macho</option>
              <option value="Hembra">Hembra</option>
            </select>
            {errors.sexo && (
              <p className="text-red-500 text-sm mt-1">{errors.sexo}</p>
            )}
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Esterilizado *
            </label>
            <select
              value={data.esterilizado !== undefined ? (data.esterilizado ? 'true' : 'false') : ''}
              onChange={(e) => onChange({ ...data, esterilizado: e.target.value === 'true' })}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            >
              <option value="">Seleccionar...</option>
              <option value="true">Sí</option>
              <option value="false">No</option>
            </select>
            {errors.esterilizado && (
              <p className="text-red-500 text-sm mt-1">{errors.esterilizado}</p>
            )}
          </div>
        </div>

        {/* Estado Fisiológico (solo para hembras) */}
        {data.sexo === 'Hembra' && (
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Estado Fisiológico
            </label>
            <select
              value={data.estado_fisiologico || 'Ninguno'}
              onChange={(e) => onChange({ ...data, estado_fisiologico: e.target.value })}
              className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-forest-green focus:border-forest-green outline-none"
            >
              <option value="Ninguno">Ninguno</option>
              <option value="Gestante">Gestante</option>
              <option value="Lactante">Lactante</option>
            </select>
          </div>
        )}
      </div>
    </div>
  );
};

export default Step1_BasicProfile;
