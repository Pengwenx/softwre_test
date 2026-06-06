<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'

const iframeUrl = 'http://localhost:5173'
const loading = ref(true)
const connError = ref(false)

function onLoad() {
  loading.value = false
}

function onError() {
  loading.value = false
  connError.value = true
}

let timer = null
onMounted(() => {
  timer = setTimeout(() => {
    if (loading.value) { loading.value = false; connError.value = true }
  }, 8000)
})
onBeforeUnmount(() => clearTimeout(timer))
</script>

<template>
  <div class="preview-container">
    <div class="preview-header">
      <span style="font-weight:600; font-size:16px; display:flex; align-items:center; gap:8px;">
        <el-icon><View /></el-icon> 3D 建筑幕墙预览
      </span>
      <div style="display:flex; align-items:center; gap:12px;">
        <el-tag type="info">端口 5173</el-tag>
        <el-button size="small" @click="$refs.frame?.contentWindow?.location.reload()">
          <el-icon><Refresh /></el-icon> 刷新
        </el-button>
        <el-button size="small" type="primary" tag="a" :href="iframeUrl" target="_blank">
          <el-icon><TopRight /></el-icon> 新窗口打开
        </el-button>
      </div>
    </div>

    <div v-if="connError" class="error-box">
      <el-result icon="warning" title="3D预览服务未启动">
        <template #sub-title>
          <p>请先启动 3dPreview 开发服务器：</p>
          <el-tag type="info" size="large" style="font-family: monospace; margin-top:8px;">
            cd 3dPreview && npm run dev
          </el-tag>
          <p style="margin-top:12px; color:#909399;">启动后刷新此页面即可。</p>
        </template>
        <template #extra>
          <el-button type="primary" @click="connError = false; loading = true; $refs.frame?.contentWindow?.location.reload()">
            重试连接
          </el-button>
        </template>
      </el-result>
    </div>

    <div v-show="loading && !connError" class="loading-box">
      <el-icon :size="40" class="spin"><Loading /></el-icon>
      <p style="margin-top:12px; color:#909399;">正在加载 3D 预览...</p>
    </div>

    <iframe
      v-show="!connError"
      ref="frame"
      :src="iframeUrl"
      class="preview-frame"
      @load="onLoad"
      @error="onError"
      allow="autoplay; fullscreen"
    />
  </div>
</template>

<style scoped>
.preview-container {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 100px);
}
.preview-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  flex-shrink: 0;
}
.preview-frame {
  flex: 1;
  width: 100%;
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  background: #fff;
}
.loading-box, .error-box {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: #fff;
  border-radius: 8px;
  border: 1px solid #e4e7ed;
}
.spin { animation: spin 1s linear infinite; }
@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
</style>
