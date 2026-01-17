import React, { useState } from 'react';
import { FaPaw, FaCheckCircle, FaHeart, FaSeedling, FaUtensils, FaFilePdf } from 'react-icons/fa';
import ModalWrapper from './ModalWrapper';
import OnboardingForm from './OnboardingForm';

const LandingPage = () => {
  const [showModal, setShowModal] = useState(false);
  return (
    <div className="min-h-screen bg-gradient-to-b from-cream-light to-white">
      {/* Hero Section */}
      <section className="relative overflow-hidden bg-gradient-to-r from-forest-green via-forest-dark to-forest-green text-white">
        {/* Background Image Overlay */}
        <div 
          className="absolute inset-0 bg-cover bg-center opacity-20"
          style={{
            backgroundImage: 'url(https://images.unsplash.com/photo-1517849845537-4d257902454a?w=1920&q=80)'
          }}
        />
        <div className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24 sm:py-32">
          <div className="text-center animate-fade-in-up">
            <h1 className="text-4xl sm:text-5xl md:text-6xl font-bold mb-6 leading-tight">
              Dale a tu mejor amigo la salud que merece
            </h1>
            <p className="text-xl sm:text-2xl mb-8 text-white/90 max-w-3xl mx-auto">
              Alimentación natural BARF personalizada. Planes nutricionales diseñados específicamente para tu mascota, promoviendo su bienestar, energía y longevidad.
            </p>
            <button
              onClick={() => setShowModal(true)}
              className="inline-flex items-center px-8 py-4 bg-orange-warm hover:bg-orange-soft text-white text-lg font-semibold rounded-2xl shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-300"
            >
              <FaPaw className="mr-2" />
              Empezar Plan Nutricional
            </button>
          </div>
        </div>
      </section>

      {/* Benefits Section */}
      <section className="py-16 sm:py-24 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl sm:text-4xl font-bold text-center text-forest-dark mb-12">
            ¿Por qué elegir alimentación BARF?
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {/* Benefit 1: Pelo y Piel */}
            <div className="bg-cream rounded-2xl p-8 shadow-md hover:shadow-xl transition-shadow duration-300 animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
              <div className="flex justify-center mb-4">
                <div className="bg-orange-soft rounded-full p-4">
                  <FaSeedling className="text-3xl text-orange-warm" />
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-3 text-center">
                Pelo y Piel
              </h3>
              <p className="text-gray-700 text-center leading-relaxed">
                Brillo natural, menos alergias y una piel más saludable gracias a los ácidos grasos esenciales y nutrientes naturales.
              </p>
            </div>

            {/* Benefit 2: Digestión */}
            <div className="bg-cream rounded-2xl p-8 shadow-md hover:shadow-xl transition-shadow duration-300 animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
              <div className="flex justify-center mb-4">
                <div className="bg-orange-soft rounded-full p-4">
                  <FaCheckCircle className="text-3xl text-orange-warm" />
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-3 text-center">
                Digestión
              </h3>
              <p className="text-gray-700 text-center leading-relaxed">
                Heces más firmes y menos olorosas. Sistema digestivo optimizado que aprovecha mejor los nutrientes.
              </p>
            </div>

            {/* Benefit 3: Vitalidad */}
            <div className="bg-cream rounded-2xl p-8 shadow-md hover:shadow-xl transition-shadow duration-300 animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
              <div className="flex justify-center mb-4">
                <div className="bg-orange-soft rounded-full p-4">
                  <FaHeart className="text-3xl text-orange-warm" />
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-3 text-center">
                Vitalidad
              </h3>
              <p className="text-gray-700 text-center leading-relaxed">
                Mayor energía, peso ideal y sistema inmunológico fortalecido. Tu mascota más activa y feliz.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works Section */}
      <section className="py-16 sm:py-24 bg-gradient-to-b from-white to-cream">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-3xl sm:text-4xl font-bold text-center text-forest-dark mb-16">
            ¿Cómo funciona?
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 lg:gap-12">
            {/* Step 1 */}
            <div className="text-center animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
              <div className="flex justify-center mb-6">
                <div className="relative">
                  <div className="bg-forest-green rounded-full p-6 w-20 h-20 flex items-center justify-center">
                    <span className="text-3xl font-bold text-white">1</span>
                  </div>
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-4">
                Completa el perfil
              </h3>
              <p className="text-gray-700 leading-relaxed">
                Cuéntanos sobre tu mascota: especie, raza, edad, peso, estado de salud y estilo de vida.
              </p>
            </div>

            {/* Step 2 */}
            <div className="text-center animate-fade-in-up" style={{ animationDelay: '0.5s' }}>
              <div className="flex justify-center mb-6">
                <div className="relative">
                  <div className="bg-forest-green rounded-full p-6 w-20 h-20 flex items-center justify-center">
                    <span className="text-3xl font-bold text-white">2</span>
                  </div>
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-4">
                Calculamos la ración
              </h3>
              <p className="text-gray-700 leading-relaxed">
                Nuestro sistema calcula automáticamente las necesidades calóricas y nutricionales específicas de tu mascota.
              </p>
            </div>

            {/* Step 3 */}
            <div className="text-center animate-fade-in-up" style={{ animationDelay: '0.6s' }}>
              <div className="flex justify-center mb-6">
                <div className="relative">
                  <div className="bg-forest-green rounded-full p-6 w-20 h-20 flex items-center justify-center">
                    <span className="text-3xl font-bold text-white">3</span>
                  </div>
                </div>
              </div>
              <h3 className="text-2xl font-bold text-forest-dark mb-4">
                Recibe tu guía
              </h3>
              <p className="text-gray-700 leading-relaxed">
                Descarga tu plan nutricional completo en PDF con raciones diarias, menús semanales y recomendaciones personalizadas.
              </p>
            </div>
          </div>

          {/* CTA Button in How It Works */}
          <div className="text-center mt-12">
            <button
              onClick={() => setShowModal(true)}
              className="inline-flex items-center px-8 py-4 bg-forest-green hover:bg-forest-dark text-white text-lg font-semibold rounded-2xl shadow-lg hover:shadow-xl transform hover:scale-105 transition-all duration-300"
            >
              <FaUtensils className="mr-2" />
              Crear Plan Ahora
            </button>
          </div>
        </div>
      </section>

      {/* Additional Section: Image with Text */}
      <section className="py-16 sm:py-24 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="order-2 lg:order-1">
              <img
                src="https://images.unsplash.com/photo-1591160690555-5debfba289f0?w=800&q=80"
                alt="Mascota feliz con comida natural"
                className="rounded-2xl shadow-xl w-full h-auto"
              />
            </div>
            <div className="order-1 lg:order-2">
              <h2 className="text-3xl sm:text-4xl font-bold text-forest-dark mb-6">
                Nutrición natural para una vida mejor
              </h2>
              <p className="text-gray-700 text-lg leading-relaxed mb-6">
                La alimentación BARF (Biologically Appropriate Raw Food) imita la dieta ancestral de perros y gatos, proporcionando los nutrientes que necesitan en su forma más natural y biodisponible.
              </p>
              <p className="text-gray-700 text-lg leading-relaxed mb-6">
                Con nuestro sistema, recibirás un plan nutricional completamente personalizado que tiene en cuenta las características únicas de tu mascota, garantizando el equilibrio perfecto de proteínas, grasas, vitaminas y minerales.
              </p>
              <button
                onClick={() => setShowModal(true)}
                className="inline-flex items-center px-6 py-3 bg-orange-warm hover:bg-orange-soft text-white font-semibold rounded-xl shadow-md hover:shadow-lg transition-all duration-300"
              >
                <FaFilePdf className="mr-2" />
                Generar mi Plan
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Footer CTA */}
      <section className="py-16 bg-forest-dark text-white">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl sm:text-4xl font-bold mb-6">
            ¿Listo para transformar la salud de tu mascota?
          </h2>
          <p className="text-xl mb-8 text-white/90">
            Comienza ahora y recibe tu plan nutricional personalizado en minutos
          </p>
          <button
            onClick={() => setShowModal(true)}
            className="inline-flex items-center px-10 py-5 bg-orange-warm hover:bg-orange-soft text-white text-xl font-bold rounded-2xl shadow-xl hover:shadow-2xl transform hover:scale-105 transition-all duration-300"
          >
            <FaPaw className="mr-3" />
            Empezar Gratis
          </button>
        </div>
      </section>

      {/* Modal con Formulario */}
      <ModalWrapper isOpen={showModal} onClose={() => setShowModal(false)}>
        <OnboardingForm />
      </ModalWrapper>

      {/* CSS Animations */}
      <style>{`
        @keyframes fade-in-up {
          from {
            opacity: 0;
            transform: translateY(30px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }

        .animate-fade-in-up {
          animation: fade-in-up 0.8s ease-out forwards;
          opacity: 0;
        }
      `}</style>
    </div>
  );
};

export default LandingPage;
