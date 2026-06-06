<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const route = useRoute()
const auth = useAuthStore()
const isCollapse = ref(false)

const activeMenu = computed(() => route.path)

function handleLogout() {
  auth.logout()
  router.push('/login')
}

const menuItems = [
  { path: '/dashboard', icon: 'HomeFilled', title: '系统总览' },
  { path: '/accounts', icon: 'UserFilled', title: '账户管理' },
  { path: '/segment', icon: 'PictureFilled', title: '图像分割' },
  { path: '/flatness', icon: 'Grid', title: '平整度检测' },
  { path: '/wind', icon: 'Cloudy', title: '风压监测' },
  { path: '/iss', icon: 'Search', title: 'ISS污渍检测' },
  { path: '/preview3d', icon: 'View', title: '3D预览' },
]
</script>

<template>
  <el-container style="height: 100vh">
    <el-aside :width="isCollapse ? '64px' : '220px'" style="transition: width .3s; background: #1d1e1f;">
      <div class="logo" :class="{ collapsed: isCollapse }">
        <el-icon :size="24" color="#409EFF"><OfficeBuilding /></el-icon>
        <span v-show="!isCollapse">智能幕墙系统</span>
      </div>
      <el-menu
        :default-active="activeMenu"
        :collapse="isCollapse"
        background-color="#1d1e1f"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
        router
        :collapse-transition="false"
      >
        <el-menu-item v-for="item in menuItems" :key="item.path" :index="item.path">
          <el-icon><component :is="item.icon" /></el-icon>
          <template #title>{{ item.title }}</template>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <el-container>
      <el-header style="display:flex; align-items:center; justify-content:space-between; border-bottom: 1px solid #e4e7ed; background:#fff; padding: 0 20px;">
        <el-icon :size="20" style="cursor:pointer" @click="isCollapse = !isCollapse"><Fold v-if="!isCollapse" /><Expand v-else /></el-icon>
        <div style="display:flex; align-items:center; gap:16px;">
          <el-tag v-if="auth.isSuperUser" type="danger" size="small">管理员</el-tag>
          <span style="font-size:14px; color:#606266;">{{ auth.username }}</span>
          <el-button text type="danger" @click="handleLogout">
            <el-icon><SwitchButton /></el-icon> 退出
          </el-button>
        </div>
      </el-header>

      <el-main style="background: #f0f2f5; padding: 20px;">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<style scoped>
.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #fff;
  font-size: 16px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  border-bottom: 1px solid #333;
}
.logo.collapsed span { display: none; }
.el-menu { border-right: none; }
</style>
