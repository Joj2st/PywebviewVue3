import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  build: {
    outDir: 'vue_dist', // 构建输出到项目根目录的dist文件夹
    emptyOutDir: true,

  }
})
