<script setup>
import { ref, onMounted } from 'vue'
import { windApi } from '../api'

const deviceCount = ref(0)

onMounted(async () => {
  try {
    const { data } = await windApi.getAllDevices()
    deviceCount.value = data.data?.devices?.length || 0
  } catch { /* ok */ }
})

const modules = [
  { title: '账户管理', desc: '用户注册、登录、权限管理', icon: 'UserFilled', color: '#409EFF', path: '/accounts', port: 8000 },
  { title: '图像分割', desc: '基于SAM的幕墙图像智能分割与分类', icon: 'PictureFilled', color: '#67C23A', path: '/segment', port: 8080 },
  { title: '平整度检测', desc: '玻璃完整性、平整度与密封胶检测', icon: 'Grid', color: '#E6A23C', path: '/flatness', port: 8280 },
  { title: '风压监测', desc: '设备管理、历史数据、异常预警', icon: 'Cloudy', color: '#F56C6C', path: '/wind', port: 8180 },
  { title: 'ISS污渍检测', desc: '基于YOLO的ISS污渍自动检测', icon: 'Search', color: '#909399', path: '/iss', port: 8081 },
  { title: '3D预览', desc: 'Unity WebGL 建筑幕墙三维可视化', icon: 'View', color: '#7C3AED', path: '/preview3d', port: 5173 },
]
</script>

<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #303133;">系统总览</h2>

    <el-row :gutter="20" style="margin-bottom: 24px;">
      <el-col :span="8">
        <el-card shadow="hover">
          <el-statistic title="子系统数量" :value="6">
            <template #prefix><el-icon color="#409EFF"><Monitor /></el-icon></template>
          </el-statistic>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <el-statistic title="后端服务端口" :value="5">
            <template #prefix><el-icon color="#67C23A"><Connection /></el-icon></template>
          </el-statistic>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <el-statistic title="监测设备数" :value="deviceCount">
            <template #prefix><el-icon color="#F56C6C"><Cpu /></el-icon></template>
          </el-statistic>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="8" v-for="m in modules" :key="m.path" style="margin-bottom: 20px;">
        <el-card shadow="hover" class="module-card" @click="$router.push(m.path)" style="cursor: pointer;">
          <div style="display: flex; align-items: center; gap: 16px;">
            <div class="module-icon" :style="{ background: m.color }">
              <el-icon :size="28" color="#fff"><component :is="m.icon" /></el-icon>
            </div>
            <div>
              <h3 style="margin: 0 0 4px; font-size: 16px;">{{ m.title }}</h3>
              <p style="margin: 0; font-size: 13px; color: #909399;">{{ m.desc }}</p>
              <el-tag size="small" style="margin-top: 6px;">端口 {{ m.port }}</el-tag>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.module-card:hover { transform: translateY(-2px); transition: transform .2s; }
.module-icon {
  width: 56px; height: 56px; border-radius: 12px;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
</style>
