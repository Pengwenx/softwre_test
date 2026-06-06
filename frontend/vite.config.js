import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5200,
    proxy: {
      '/api/account': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/account/, '/account')
      },
      '/api/segment': {
        target: 'http://127.0.0.1:8080',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/segment/, '/backend')
      },
      '/api/flatness': {
        target: 'http://127.0.0.1:8280',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/flatness/, '')
      },
      '/api/wind': {
        target: 'http://127.0.0.1:8180',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/wind/, '/api')
      },
      '/api/iss': {
        target: 'http://127.0.0.1:8081',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/iss/, '')
      },
    }
  }
})
