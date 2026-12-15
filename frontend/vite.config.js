import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Moi request /api/* duoc chuyen tiep sang backend Spring Boot (cong 8080).
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    // KAN-23: cho phep mo qua dia chi chuyen tiep cong cua GitHub Codespaces.
    allowedHosts: ['.app.github.dev', 'localhost'],
    proxy: {
      '/api': 'http://localhost:8080',
    },
  },
})
