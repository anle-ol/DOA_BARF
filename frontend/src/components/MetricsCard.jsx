import React from 'react';

const MetricsCard = ({ title, value, subtitle, icon: Icon, trend }) => {
  return (
    <div className="bg-white rounded-xl shadow-sm p-6">
      <div className="flex items-start justify-between mb-4">
        <div>
          <p className="text-sm text-gray-500 mb-1">{title}</p>
          <h3 className="text-2xl font-bold text-gray-800">{value}</h3>
          {subtitle && (
            <p className="text-xs text-gray-500 mt-1">{subtitle}</p>
          )}
        </div>
        {Icon && (
          <div className="bg-teal-50 p-3 rounded-lg">
            <Icon className="text-teal-primary text-xl" />
          </div>
        )}
      </div>
      {trend && (
        <div className="mt-4">
          {trend}
        </div>
      )}
    </div>
  );
};

export default MetricsCard;
