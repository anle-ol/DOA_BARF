import React, { useState } from 'react';
import { FaCheckCircle, FaSpinner, FaExclamationCircle } from 'react-icons/fa';
import Step1_BasicProfile from './Step1_BasicProfile';
import Step2_PhysicalEval from './Step2_PhysicalEval';
import Step3_Clinical from './Step3_Clinical';
import Step4_History from './Step4_History';
import axios from 'axios';

const OnboardingForm = () => {
  const [currentStep, setCurrentStep] = useState(1);
  const [formData, setFormData] = useState({
    // Step 1
    especie: '',
    nombre: '',
    edad: '',
    peso_kg: '',
    raza: '',
    sexo: '',
    esterilizado: undefined,
    // Step 2
    bcs: null,
    estilo_vida: '',
    // Step 3
    patologias: [],
    alergias_carnes: [],
    alergias_frutas: [],
    alergias_vegetales: [],
    // Step 4
    dieta_actual: '',
    // Estado fisiológico
    estado_fisiologico: 'Ninguno',
  });

  const [errors, setErrors] = useState({});
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState(null);

  const totalSteps = 4;

  const validateStep = (step) => {
    const newErrors = {};

    if (step === 1) {
      if (!formData.especie) newErrors.especie = 'Selecciona la especie';
      if (!formData.edad || formData.edad <= 0) newErrors.edad = 'Ingresa una edad válida';
      if (!formData.peso_kg || formData.peso_kg <= 0) newErrors.peso_kg = 'Ingresa un peso válido';
      if (!formData.raza) newErrors.raza = 'Selecciona o ingresa una raza';
      if (!formData.sexo) newErrors.sexo = 'Selecciona el sexo';
      if (formData.esterilizado === undefined) newErrors.esterilizado = 'Indica si está esterilizado';
    }

    if (step === 2) {
      if (!formData.bcs) newErrors.bcs = 'Selecciona la condición corporal';
      if (!formData.estilo_vida) newErrors.estilo_vida = 'Selecciona el estilo de vida';
    }

    if (step === 4) {
      if (!formData.dieta_actual) newErrors.dieta_actual = 'Selecciona la dieta actual';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleNext = () => {
    if (validateStep(currentStep)) {
      if (currentStep < totalSteps) {
        setCurrentStep(currentStep + 1);
      }
    }
  };

  const handleBack = () => {
    if (currentStep > 1) {
      setCurrentStep(currentStep - 1);
    }
  };

  const handleSubmit = async () => {
    if (!validateStep(4)) return;

    setLoading(true);
    setError(null);
    setSuccess(false);

    try {
      // Preparar datos según el modelo del backend
      const requestData = {
        perfil: {
          especie: formData.especie,
          edad: parseFloat(formData.edad),
          raza: formData.raza,
          sexo: formData.sexo,
          esterilizado: formData.esterilizado,
          nombre: formData.nombre || null,
          peso_kg: parseFloat(formData.peso_kg),
        },
        estado_fisiologico: {
          estado: formData.estado_fisiologico,
        },
        evaluacion_fisica: {
          bcs: formData.bcs,
          estilo_vida: formData.estilo_vida,
        },
        datos_clinicos: {
          patologias: formData.patologias,
          alergias_carnes: formData.alergias_carnes,
          alergias_frutas: formData.alergias_frutas,
          alergias_vegetales: formData.alergias_vegetales,
        },
        historial_dieta: {
          dieta_actual: formData.dieta_actual,
        },
      };

      const response = await axios.post(
        'http://localhost:8000/api/generate-plan',
        requestData,
        {
          responseType: 'blob',
        }
      );

      // Crear link de descarga
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `plan_nutricion_${formData.nombre || 'mascota'}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();

      setSuccess(true);
      setLoading(false);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error al generar el plan. Por favor intenta de nuevo.');
      setLoading(false);
    }
  };

  const updateFormData = (stepData) => {
    setFormData({ ...formData, ...stepData });
  };

  const progress = (currentStep / totalSteps) * 100;

  return (
    <div className="max-w-4xl mx-auto">
      {/* Progress Bar */}
      <div className="mb-6">
        <div className="flex justify-between mb-2">
          <span className="text-sm font-medium text-gray-700">
            Paso {currentStep} de {totalSteps}
          </span>
          <span className="text-sm font-medium text-forest-green">
            {Math.round(progress)}%
          </span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-forest-green h-2 rounded-full transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {/* Form Steps */}
      {!success && !loading && (
        <>
          {currentStep === 1 && (
            <Step1_BasicProfile
              data={formData}
              onChange={updateFormData}
              errors={errors}
            />
          )}
          {currentStep === 2 && (
            <Step2_PhysicalEval
              data={formData}
              onChange={updateFormData}
              errors={errors}
            />
          )}
          {currentStep === 3 && (
            <Step3_Clinical
              data={formData}
              onChange={updateFormData}
              errors={errors}
            />
          )}
          {currentStep === 4 && (
            <Step4_History
              data={formData}
              onChange={updateFormData}
              errors={errors}
            />
          )}

          {/* Navigation Buttons */}
          <div className="mt-6 flex justify-between">
            <button
              onClick={handleBack}
              disabled={currentStep === 1}
              className="px-6 py-3 border-2 border-forest-green text-forest-green rounded-lg font-medium hover:bg-cream transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              Anterior
            </button>
            {currentStep < totalSteps ? (
              <button
                onClick={handleNext}
                className="px-6 py-3 bg-forest-green hover:bg-forest-dark text-white rounded-lg font-medium transition-colors"
              >
                Siguiente
              </button>
            ) : (
              <button
                onClick={handleSubmit}
                className="px-6 py-3 bg-forest-green hover:bg-forest-dark text-white rounded-lg font-medium transition-colors"
              >
                Generar Plan
              </button>
            )}
          </div>
        </>
      )}

      {/* Loading State */}
      {loading && (
        <div className="bg-white rounded-xl shadow-sm p-12 text-center">
          <FaSpinner className="text-5xl text-forest-green animate-spin mx-auto mb-4" />
          <h3 className="text-xl font-bold text-gray-800 mb-2">Generando Plan Nutricional</h3>
          <p className="text-gray-600">Por favor espera mientras procesamos los cálculos...</p>
        </div>
      )}

      {/* Success State */}
      {success && (
        <div className="bg-white rounded-xl shadow-sm p-12 text-center">
          <FaCheckCircle className="text-5xl text-green-500 mx-auto mb-4" />
          <h3 className="text-xl font-bold text-gray-800 mb-2">¡Plan Generado Exitosamente!</h3>
          <p className="text-gray-600 mb-6">El PDF se ha descargado automáticamente.</p>
          <button
            onClick={() => {
              setSuccess(false);
              setCurrentStep(1);
              setFormData({
                especie: '',
                nombre: '',
                edad: '',
                peso_kg: '',
                raza: '',
                sexo: '',
                esterilizado: undefined,
                bcs: null,
                estilo_vida: '',
                patologias: [],
                alergias_carnes: [],
                alergias_frutas: [],
                alergias_vegetales: [],
                dieta_actual: '',
                estado_fisiologico: 'Ninguno',
              });
            }}
            className="px-6 py-3 bg-forest-green hover:bg-forest-dark text-white rounded-lg font-medium transition-colors"
          >
            Generar Nuevo Plan
          </button>
        </div>
      )}

      {/* Error State */}
      {error && (
        <div className="bg-white rounded-xl shadow-sm p-6 border-l-4 border-red-500">
          <div className="flex items-center space-x-3">
            <FaExclamationCircle className="text-red-500 text-2xl" />
            <div>
              <h3 className="font-bold text-red-800 mb-1">Error</h3>
              <p className="text-red-600">{error}</p>
            </div>
          </div>
          <button
            onClick={() => {
              setError(null);
              setLoading(false);
            }}
            className="mt-4 px-4 py-2 bg-red-500 hover:bg-red-600 text-white rounded-lg text-sm"
          >
            Cerrar
          </button>
        </div>
      )}
    </div>
  );
};

export default OnboardingForm;
