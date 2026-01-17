import React, { useState, useEffect } from 'react';
import { FaHeartbeat } from 'react-icons/fa';
import axios from 'axios';

const Step3_Clinical = ({ data, onChange, errors }) => {
  const [patologias, setPatologias] = useState([]);

  useEffect(() => {
    // Cargar patologías desde la API
    const cargarPatologias = async () => {
      try {
        const response = await axios.get('http://localhost:8000/api/pathologies');
        setPatologias(response.data.patologias || []);
      } catch (error) {
        console.error('Error cargando patologías:', error);
        setPatologias([
          'Artrosis', 'Cáncer', 'Diabetes', 'Displasia', 'Enfermedad Cardíaca',
          'Enfermedad Digestiva', 'Enfermedad Hepática', 'Enfermedad Renal',
          'Epilepsia', 'Hipotiroidismo', 'Pancreatitis', 'Problemas Dérmicos'
        ]);
      }
    };
    cargarPatologias();
  }, []);

  const togglePatologia = (patologia) => {
    const actuales = data.patologias || [];
    const nuevas = actuales.includes(patologia)
      ? actuales.filter(p => p !== patologia)
      : [...actuales, patologia];
    onChange({ ...data, patologias: nuevas });
  };

  const toggleAlergia = (tipo, item) => {
    const key = `alergias_${tipo}`;
    const actuales = data[key] || [];
    const nuevas = actuales.includes(item)
      ? actuales.filter(a => a !== item)
      : [...actuales, item];
    onChange({ ...data, [key]: nuevas });
  };

  const carnes = ['Pollo', 'Pavo', 'Res', 'Cordero', 'Cerdo', 'Conejo', 'Venado', 'Pato'];
  const frutas = ['Manzana', 'Pera', 'Plátano', 'Arándanos', 'Fresas', 'Mango', 'Papaya', 'Melón', 'Sandía', 'Piña'];
  const vegetales = ['Zanahoria', 'Calabaza', 'Calabacín', 'Espinaca', 'Brócoli', 'Coliflor', 'Judías verdes', 'Pepino', 'Lechuga', 'Apio'];

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex items-center space-x-2 mb-6">
        <div className="bg-cream p-2 rounded-lg">
          <FaHeartbeat className="text-forest-green" />
        </div>
        <h2 className="text-xl font-bold text-gray-800">Datos Clínicos</h2>
      </div>

      <div className="space-y-8">
        {/* Patologías */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Patologías Presentes
          </label>
          <div className="grid grid-cols-3 gap-3">
            {patologias.map((patologia) => {
              const seleccionada = (data.patologias || []).includes(patologia);
              return (
                <button
                  key={patologia}
                  type="button"
                  onClick={() => togglePatologia(patologia)}
                  className={`p-3 border-2 rounded-lg transition-all text-left ${
                    seleccionada
                      ? 'border-forest-green bg-cream font-medium'
                      : 'border-gray-300 hover:border-forest-light hover:bg-gray-50'
                  }`}
                >
                  {patologia}
                </button>
              );
            })}
          </div>
        </div>

        {/* Alergias - Carnes */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Alergias a Carnes (Excluir)
          </label>
          <div className="flex flex-wrap gap-2">
            {carnes.map((carne) => {
              const seleccionada = (data.alergias_carnes || []).includes(carne);
              return (
                <button
                  key={carne}
                  type="button"
                  onClick={() => toggleAlergia('carnes', carne)}
                  className={`px-4 py-2 rounded-full border-2 transition-all ${
                    seleccionada
                      ? 'bg-forest-green text-white border-forest-green'
                      : 'bg-white text-gray-700 border-gray-300 hover:border-forest-light'
                  }`}
                >
                  {carne}
                </button>
              );
            })}
          </div>
        </div>

        {/* Alergias - Frutas */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Alergias a Frutas (Excluir)
          </label>
          <div className="flex flex-wrap gap-2">
            {frutas.map((fruta) => {
              const seleccionada = (data.alergias_frutas || []).includes(fruta);
              return (
                <button
                  key={fruta}
                  type="button"
                  onClick={() => toggleAlergia('frutas', fruta)}
                  className={`px-4 py-2 rounded-full border-2 transition-all ${
                    seleccionada
                      ? 'bg-forest-green text-white border-forest-green'
                      : 'bg-white text-gray-700 border-gray-300 hover:border-forest-light'
                  }`}
                >
                  {fruta}
                </button>
              );
            })}
          </div>
        </div>

        {/* Alergias - Vegetales */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Alergias a Vegetales (Excluir)
          </label>
          <div className="flex flex-wrap gap-2">
            {vegetales.map((vegetal) => {
              const seleccionada = (data.alergias_vegetales || []).includes(vegetal);
              return (
                <button
                  key={vegetal}
                  type="button"
                  onClick={() => toggleAlergia('vegetales', vegetal)}
                  className={`px-4 py-2 rounded-full border-2 transition-all ${
                    seleccionada
                      ? 'bg-forest-green text-white border-forest-green'
                      : 'bg-white text-gray-700 border-gray-300 hover:border-forest-light'
                  }`}
                >
                  {vegetal}
                </button>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Step3_Clinical;
