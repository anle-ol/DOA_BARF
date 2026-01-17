import React from 'react';
import { FaCouch, FaWalking, FaTrophy } from 'react-icons/fa';

const Step2_PhysicalEval = ({ data, onChange, errors }) => {
  const bcsOptions = [
    { value: 1, label: '1 - Muy Delgado', desc: 'Costillas, columna y huesos pélvicos muy visibles' },
    { value: 2, label: '2 - Delgado', desc: 'Costillas fácilmente palpables, cintura muy marcada' },
    { value: 3, label: '3 - Ideal', desc: 'Costillas palpables, cintura visible desde arriba' },
    { value: 4, label: '4 - Sobrepeso', desc: 'Costillas difíciles de palpar, cintura poco visible' },
    { value: 5, label: '5 - Obeso', desc: 'Costillas no palpables, sin cintura, grasa abdominal' },
  ];

  const estiloVidaOptions = [
    { value: 'Sedentario', icon: FaCouch, k: 1.0, desc: 'Poco ejercicio, vida en interiores' },
    { value: 'Activo', icon: FaWalking, k: 1.6, desc: 'Ejercicio regular, paseos diarios' },
    { value: 'Atleta', icon: FaTrophy, k: 2.0, desc: 'Alto nivel de actividad física' },
  ];

  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex items-center space-x-2 mb-6">
        <div className="bg-cream p-2 rounded-lg">
          <FaWalking className="text-forest-green" />
        </div>
        <h2 className="text-xl font-bold text-gray-800">Evaluación Física</h2>
      </div>

      <div className="space-y-8">
        {/* BCS */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Condición Corporal (BCS) - Escala 1 a 5 *
          </label>
          <div className="grid grid-cols-5 gap-3">
            {bcsOptions.map((option) => (
              <button
                key={option.value}
                type="button"
                onClick={() => onChange({ ...data, bcs: option.value })}
                className={`p-4 border-2 rounded-lg transition-all text-center ${
                  data.bcs === option.value
                    ? 'border-forest-green bg-cream shadow-md'
                    : 'border-gray-300 hover:border-forest-light hover:bg-gray-50'
                }`}
              >
                <div className="text-2xl font-bold mb-1">{option.value}</div>
                <div className="text-xs font-medium mb-1">{option.label.split(' - ')[1]}</div>
                <div className="text-xs text-gray-500">{option.desc}</div>
              </button>
            ))}
          </div>
          {errors.bcs && (
            <p className="text-red-500 text-sm mt-2">{errors.bcs}</p>
          )}
        </div>

        {/* Estilo de Vida */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-4">
            Estilo de Vida *
          </label>
          <div className="grid grid-cols-3 gap-4">
            {estiloVidaOptions.map((option) => {
              const Icon = option.icon;
              return (
                <button
                  key={option.value}
                  type="button"
                  onClick={() => onChange({ ...data, estilo_vida: option.value })}
                  className={`p-6 border-2 rounded-lg transition-all text-center ${
                    data.estilo_vida === option.value
                      ? 'border-forest-green bg-cream shadow-md'
                      : 'border-gray-300 hover:border-forest-light hover:bg-gray-50'
                  }`}
                >
                  <Icon className="text-3xl mx-auto mb-3 text-forest-green" />
                  <div className="font-bold text-gray-800 mb-1">{option.value}</div>
                  <div className="text-xs text-gray-500 mb-2">K = {option.k}</div>
                  <div className="text-xs text-gray-600">{option.desc}</div>
                </button>
              );
            })}
          </div>
          {errors.estilo_vida && (
            <p className="text-red-500 text-sm mt-2">{errors.estilo_vida}</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default Step2_PhysicalEval;
