import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      // 將 /api 路徑代理到後端（假設後端在 8000）
      '/papers': 'http://localhost:8000',
      '/ingest': 'http://localhost:8000',
      '/qa': 'http://localhost:8000'
    }
  }
})
