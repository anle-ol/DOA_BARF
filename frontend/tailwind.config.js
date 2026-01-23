/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'teal-primary': '#14B8A6',
        'teal-light': '#5EEAD4',
        'teal-dark': '#0D9488',
        'teal-very-light': '#99F6E4',
        'forest-green': '#2D5016',
        'forest-dark': '#1A3009',
        'forest-light': '#4A7C2A',
        'cream': '#F5F1E8',
        'cream-light': '#FAF8F3',
        'orange-soft': '#FFB88C',
        'orange-warm': '#FF9A56',
      },
    },
  },
  plugins: [],
}
