import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Moi request /api/* duoc chuyen tiep sang backend Spring Boot (cong 8080).
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': 'http://localhost:8080',
    },
  },
})
