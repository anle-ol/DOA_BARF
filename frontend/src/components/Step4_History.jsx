import React from 'react';
import { FaUtensils } from 'react-icons/fa';

const Step4_History = ({ data, onChange, errors }) => {
  const dietas = [
    { value: 'Concentrado', icon: '🥫', desc: 'Alimento procesado comercial' },
    { value: 'Cocinado', icon: '🍲', desc: 'Dieta casera cocinada' },
    { value: 'BARF', icon: '🥩', desc: 'Dieta cruda biológicamente apropiada' },
  ];

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex items-center space-x-2 mb-6">
        <div className="bg-cream p-2 rounded-lg">
          <FaUtensils className="text-forest-green" />
        </div>
        <h2 className="text-xl font-bold text-gray-800">Historial de Dieta</h2>
      </div>

      <div className="space-y-6">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Dieta Actual *
          </label>
          <div className="grid grid-cols-3 gap-4">
            {dietas.map((dieta) => (
              <button
                key={dieta.value}
                type="button"
                onClick={() => onChange({ ...data, dieta_actual: dieta.value })}
                className={`p-6 border-2 rounded-lg transition-all text-center ${
                  data.dieta_actual === dieta.value
                    ? 'border-forest-green bg-cream shadow-md'
                    : 'border-gray-300 hover:border-forest-light hover:bg-gray-50'
                }`}
              >
                <div className="text-4xl mb-3">{dieta.icon}</div>
                <div className="font-bold text-gray-800 mb-1">{dieta.value}</div>
                <div className="text-xs text-gray-500">{dieta.desc}</div>
              </button>
            ))}
          </div>
          {errors.dieta_actual && (
            <p className="text-red-500 text-sm mt-2">{errors.dieta_actual}</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default Step4_History;
