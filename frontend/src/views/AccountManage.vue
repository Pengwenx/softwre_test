<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { accountApi } from '../api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const loading = ref(false)
const usersMap = ref({})

const systemLabels = {
  access_system_a: 'A - 图像分割',
  access_system_b: 'B - 缺陷检测',
  access_system_c: 'C - 平整度检测',
  access_system_d: 'D - 风压监测',
  access_system_e: 'E - ISS检测',
  access_system_f: 'F - ISS软件',
  access_system_g: 'G - 3D预览',
}

async function loadPermissions() {
  loading.value = true
  try {
    const { data } = await accountApi.getAllPermissions()
    usersMap.value = data.data || {}
  } catch (e) {
    ElMessage.error('获取权限失败: ' + (e.response?.data?.message || e.message))
  } finally {
    loading.value = false
  }
}

async function savePermission(username, field, value) {
  try {
    await accountApi.updatePermission({ [username]: { [field]: value } })
    ElMessage.success('权限已更新')
  } catch (e) {
    ElMessage.error('更新失败: ' + (e.response?.data?.message || e.message))
    loadPermissions()
  }
}

const userRows = ref([])
function buildRows() {
  userRows.value = Object.entries(usersMap.value).map(([username, perms]) => ({
    username,
    ...perms
  }))
}

onMounted(async () => {
  await loadPermissions()
  buildRows()
})

function onSwitchChange(row, field) {
  savePermission(row.username, field, row[field])
}
</script>

<template>
  <div>
    <el-card>
      <template #header>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-weight:600; font-size:16px;">
            <el-icon><UserFilled /></el-icon> 用户权限管理
          </span>
          <el-button type="primary" @click="loadPermissions().then(buildRows)" :loading="loading">
            <el-icon><Refresh /></el-icon> 刷新
          </el-button>
        </div>
      </template>

      <el-table :data="userRows" v-loading="loading" stripe border style="width:100%">
        <el-table-column prop="username" label="用户名" width="200" fixed />
        <el-table-column label="超级管理员" width="120" align="center">
          <template #default="{ row }">
            <el-tag :type="row.is_superuser ? 'danger' : 'info'" size="small">
              {{ row.is_superuser ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column v-for="(label, field) in systemLabels" :key="field" :label="label" min-width="140" align="center">
          <template #default="{ row }">
            <el-switch
              v-model="row[field]"
              @change="onSwitchChange(row, field)"
              :disabled="!auth.isSuperUser"
            />
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>
