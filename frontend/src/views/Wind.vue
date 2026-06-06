<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { windApi } from '../api'

const activeTab = ref('devices')

// ============ Devices ============
const devices = ref([])
const devLoading = ref(false)
const showAddDialog = ref(false)
const addForm = ref({ deviceId: '', deviceName: '', offset: 0, lowerOuliter: -10, higherOuliter: 10 })

async function loadDevices() {
  devLoading.value = true
  try {
    const { data } = await windApi.getAllDevices()
    devices.value = data.data?.devices || []
  } catch (e) {
    ElMessage.error('获取设备失败: ' + e.message)
  } finally {
    devLoading.value = false
  }
}

async function addDevice() {
  try {
    await windApi.addDevice(addForm.value)
    ElMessage.success('设备添加成功')
    showAddDialog.value = false
    addForm.value = { deviceId: '', deviceName: '', offset: 0, lowerOuliter: -10, higherOuliter: 10 }
    loadDevices()
  } catch (e) {
    ElMessage.error(e.response?.data?.msg || '添加失败')
  }
}

async function deleteDevice(id) {
  try {
    await ElMessageBox.confirm('确定删除该设备？', '提示', { type: 'warning' })
    await windApi.deleteDevice(id)
    ElMessage.success('删除成功')
    loadDevices()
  } catch { /* cancelled */ }
}

// ============ Historical Data ============
const histForm = ref({ deviceId: '', startTime: '', endTime: '' })
const histData = ref(null)
const histLoading = ref(false)

async function queryHistorical() {
  histLoading.value = true
  histData.value = null
  try {
    const params = { deviceId: histForm.value.deviceId }
    if (histForm.value.startTime) params.startTime = new Date(histForm.value.startTime).getTime()
    if (histForm.value.endTime) params.endTime = new Date(histForm.value.endTime).getTime()
    const { data } = await windApi.getHistoricalData(params)
    histData.value = data.data
    ElMessage.success(`查询到 ${data.data?.time?.length || 0} 条数据`)
  } catch (e) {
    ElMessage.error(e.response?.data?.msg || e.message)
  } finally {
    histLoading.value = false
  }
}

// ============ Warnings ============
const warnForm = ref({ deviceId: '', pageNo: 1, pageSize: 10 })
const warnData = ref(null)
const warnLoading = ref(false)

async function queryWarnings() {
  warnLoading.value = true
  try {
    const { data } = await windApi.getWarnings(warnForm.value)
    warnData.value = data.data
  } catch (e) {
    ElMessage.error(e.response?.data?.msg || e.message)
  } finally {
    warnLoading.value = false
  }
}

function onPageChange(page) {
  warnForm.value.pageNo = page
  queryWarnings()
}

onMounted(() => {
  loadDevices()
})
</script>

<template>
  <el-card>
    <template #header>
      <span style="font-weight:600; font-size:16px;">
        <el-icon><Cloudy /></el-icon> 风压监测系统
      </span>
      <el-tag type="danger" style="margin-left:8px">端口 8180</el-tag>
    </template>

    <el-tabs v-model="activeTab">
      <!-- Devices -->
      <el-tab-pane label="设备管理" name="devices">
        <div style="margin-bottom:16px;">
          <el-button type="primary" @click="showAddDialog = true"><el-icon><Plus /></el-icon> 添加设备</el-button>
          <el-button @click="loadDevices" :loading="devLoading"><el-icon><Refresh /></el-icon> 刷新</el-button>
        </div>
        <el-table :data="devices" v-loading="devLoading" stripe border>
          <el-table-column prop="deviceId" label="设备ID" width="120" />
          <el-table-column prop="deviceName" label="设备名称" width="160" />
          <el-table-column prop="offset" label="偏移量" width="100" />
          <el-table-column prop="lowerOuliter" label="下限阈值" width="120" />
          <el-table-column prop="higherOuliter" label="上限阈值" width="120" />
          <el-table-column label="操作" width="120" fixed="right">
            <template #default="{ row }">
              <el-button type="danger" size="small" text @click="deleteDevice(row.deviceId)">
                <el-icon><Delete /></el-icon> 删除
              </el-button>
            </template>
          </el-table-column>
        </el-table>

        <el-dialog v-model="showAddDialog" title="添加设备" width="480px">
          <el-form :model="addForm" label-width="100px">
            <el-form-item label="设备ID"><el-input v-model="addForm.deviceId" /></el-form-item>
            <el-form-item label="设备名称"><el-input v-model="addForm.deviceName" /></el-form-item>
            <el-form-item label="偏移量"><el-input-number v-model="addForm.offset" :step="0.1" /></el-form-item>
            <el-form-item label="下限阈值"><el-input-number v-model="addForm.lowerOuliter" :step="1" /></el-form-item>
            <el-form-item label="上限阈值"><el-input-number v-model="addForm.higherOuliter" :step="1" /></el-form-item>
          </el-form>
          <template #footer>
            <el-button @click="showAddDialog = false">取消</el-button>
            <el-button type="primary" @click="addDevice">确认添加</el-button>
          </template>
        </el-dialog>
      </el-tab-pane>

      <!-- Historical Data -->
      <el-tab-pane label="历史数据" name="historical">
        <el-form inline>
          <el-form-item label="设备ID">
            <el-select v-model="histForm.deviceId" placeholder="选择设备" clearable style="width:160px;">
              <el-option v-for="d in devices" :key="d.deviceId" :label="d.deviceName" :value="d.deviceId" />
            </el-select>
          </el-form-item>
          <el-form-item label="开始时间">
            <el-date-picker v-model="histForm.startTime" type="datetime" placeholder="开始" />
          </el-form-item>
          <el-form-item label="结束时间">
            <el-date-picker v-model="histForm.endTime" type="datetime" placeholder="结束" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="queryHistorical" :loading="histLoading">查询</el-button>
          </el-form-item>
        </el-form>
        <div v-if="histData" style="margin-top:16px;">
          <el-descriptions border :column="2" v-if="histData.deviceInfo?.deviceId">
            <el-descriptions-item label="设备ID">{{ histData.deviceInfo.deviceId }}</el-descriptions-item>
            <el-descriptions-item label="设备名称">{{ histData.deviceInfo.deviceName }}</el-descriptions-item>
          </el-descriptions>
          <el-table :data="histData.time?.map((t, i) => ({ time: t, x: histData.xData[i], y: histData.yData[i], z: histData.zData[i] })) || []" border stripe style="margin-top:12px;" max-height="400">
            <el-table-column prop="time" label="时间" width="200" />
            <el-table-column prop="x" label="X轴数据" />
            <el-table-column prop="y" label="Y轴数据" />
            <el-table-column prop="z" label="Z轴数据" />
          </el-table>
        </div>
      </el-tab-pane>

      <!-- Warnings -->
      <el-tab-pane label="预警记录" name="warnings">
        <el-form inline>
          <el-form-item label="设备ID">
            <el-select v-model="warnForm.deviceId" placeholder="全部设备" clearable style="width:160px;">
              <el-option v-for="d in devices" :key="d.deviceId" :label="d.deviceName" :value="d.deviceId" />
            </el-select>
          </el-form-item>
          <el-form-item label="每页条数">
            <el-input-number v-model="warnForm.pageSize" :min="1" :max="100" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="warnForm.pageNo = 1; queryWarnings()" :loading="warnLoading">查询</el-button>
          </el-form-item>
        </el-form>
        <div v-if="warnData">
          <el-table :data="warnData.records || []" border stripe style="margin-top:12px;">
            <el-table-column prop="recordId" label="记录ID" width="100" />
            <el-table-column prop="deviceId" label="设备ID" width="100" />
            <el-table-column prop="deviceName" label="设备名称" width="120" />
            <el-table-column prop="pushTime" label="推送时间" width="180" />
            <el-table-column prop="level" label="级别" width="80">
              <template #default="{ row }">
                <el-tag :type="row.level === '严重' ? 'danger' : 'warning'" size="small">{{ row.level }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="emails" label="通知邮箱" />
          </el-table>
          <el-pagination style="margin-top:16px; justify-content:center;"
            layout="prev, pager, next, total"
            :total="warnData.total || 0"
            :page-size="warnForm.pageSize"
            :current-page="warnData.currentNum"
            @current-change="onPageChange" />
        </div>
      </el-tab-pane>
    </el-tabs>
  </el-card>
</template>
