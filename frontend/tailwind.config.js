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
      },
    },
  },
  plugins: [],
}
