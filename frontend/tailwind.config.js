/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'vybly-dark': '#0f172a',
        'vybly-accent': '#8b5cf6', // Violet
        'vybly-code': '#1e293b',
      }
    },
  },
  plugins: [],
}
