import React from 'react';

const WelcomeBanner = ({ userName = "Usuario" }) => {
  const currentDate = new Date().toLocaleDateString('es-ES', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  });

  return (
    <div className="mb-6">
      <h1 className="text-2xl font-bold text-gray-800 mb-2">
        Bienvenido de vuelta, {userName}
      </h1>
      <p className="text-gray-600">{currentDate}</p>
    </div>
  );
};

export default WelcomeBanner;
