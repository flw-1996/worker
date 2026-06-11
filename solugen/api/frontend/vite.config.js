import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// 切换代理目标：true = 远程服务器，false = 本地
const USE_REMOTE = false;
const target = USE_REMOTE
  ? "https://solugen.cnbj.gic.ericsson.se"
  : "http://localhost:5000";

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  define: {
    global: "window",
  },
  resolve: {
    alias: {
      "@": "/src",
      "#": "/src/hooks",
    },
  },
  css: {
    preprocessorOptions: {
      less: {
        javascriptEnabled: true,
        charset: false,
      },
    },
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules')) {
            return 'vendor';
          }
        }
      }
    }
  },
  server: {
    hmr: true,
    proxy: {
      "/plantuml": {
        target,
        changeOrigin: true,
        secure: false,
      },
      "/api/solu/": {
        target,
        changeOrigin: true,
        ws: true,
        secure: false,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
      "/solu/": {
        target,
        changeOrigin: true,
        secure: false,
        ws: true,
      },
      "/solu/auth/azure/callback": {
        target,
        changeOrigin: true,
        secure: false,
        headers: {
          'X-Forwarded-Host': 'localhost:5173',
          'X-Forwarded-Proto': 'http'
        }
      },
      "/solu/kirocli/ws3": {
        target: target.replace('http', 'ws').replace('https', 'wss'),
        changeOrigin: true,
        ws: true,
        secure: false,
      },
      "^/solu/stream/": {
        target,
        changeOrigin: true,
        secure: false,
        configure: (proxy, options) => {
          proxy.on('proxyReq', (proxyReq, req, res) => {
            proxyReq.setHeader('Connection', 'keep-alive');
          });
          proxy.on('proxyRes', (proxyRes, req, res) => {
            proxyRes.headers['Cache-Control'] = 'no-cache';
          });
        },
      },
      "^\/solu\/agents\/": {
        target,
        changeOrigin: true,
        secure: false,
        configure: (proxy, options) => {
          proxy.on('proxyReq', (proxyReq, req, res) => {
            proxyReq.setHeader('Connection', 'keep-alive');
          });
          proxy.on('proxyRes', (proxyRes, req, res) => {
            proxyRes.headers['Cache-Control'] = 'no-cache';
          });
        },
      },
    },
  },
});