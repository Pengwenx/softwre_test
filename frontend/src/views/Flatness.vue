<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { flatnessApi } from '../api'

const activeTab = ref('integrity')

// --- Glass Integrity ---
const intFile = ref(null)
const intLoading = ref(false)
const intResult = ref('')

function onIntFileChange(f) { intFile.value = f.raw }

async function doIntegrity() {
  if (!intFile.value) { ElMessage.warning('请先选择图片'); return }
  intLoading.value = true
  intResult.value = ''
  try {
    const { data } = await flatnessApi.detectIntegrity(intFile.value)
    intResult.value = typeof data === 'string' ? data : JSON.stringify(data)
    ElMessage.success('检测完成')
  } catch (e) {
    ElMessage.error('检测失败: ' + e.message)
  } finally {
    intLoading.value = false
  }
}

// --- Flatness Detection ---
const flatFile = ref(null)
const flatLoading = ref(false)
const flatResult = ref(null)

function onFlatFileChange(f) { flatFile.value = f.raw }

async function doFlatness() {
  if (!flatFile.value) { ElMessage.warning('请先选择图片'); return }
  flatLoading.value = true
  flatResult.value = null
  try {
    const { data } = await flatnessApi.detectFlatness(flatFile.value)
    flatResult.value = data
    ElMessage.success('检测完成')
  } catch (e) {
    ElMessage.error('检测失败: ' + e.message)
  } finally {
    flatLoading.value = false
  }
}

// --- Sealant Detection ---
const sealFile = ref(null)
const sealLoading = ref(false)
const sealResult = ref(null)

function onSealFileChange(f) { sealFile.value = f.raw }

async function doSealant() {
  if (!sealFile.value) { ElMessage.warning('请先选择图片'); return }
  sealLoading.value = true
  sealResult.value = null
  try {
    const { data } = await flatnessApi.detectSealant(sealFile.value)
    sealResult.value = data
    ElMessage.success('检测完成')
  } catch (e) {
    ElMessage.error('检测失败: ' + e.message)
  } finally {
    sealLoading.value = false
  }
}
</script>

<template>
  <el-card>
    <template #header>
      <span style="font-weight:600; font-size:16px;">
        <el-icon><Grid /></el-icon> 平整度检测系统
      </span>
      <el-tag type="warning" style="margin-left:8px">端口 8280</el-tag>
    </template>

    <el-tabs v-model="activeTab">
      <!-- Glass Integrity -->
      <el-tab-pane label="玻璃完整性检测" name="integrity">
        <p style="color:#909399; margin-bottom:16px;">上传玻璃幕墙照片，检测玻璃是否完整或破碎。</p>
        <el-upload drag :auto-upload="false" :show-file-list="false" accept="image/*" @change="onIntFileChange">
          <el-icon :size="40"><UploadFilled /></el-icon>
          <div>拖拽图片到此处或 <em>点击上传</em></div>
        </el-upload>
        <div v-if="intFile" style="margin:12px 0;"><el-tag>{{ intFile.name }}</el-tag></div>
        <el-button type="primary" @click="doIntegrity" :loading="intLoading" style="margin-top:12px;">开始检测</el-button>
        <el-alert v-if="intResult" style="margin-top:16px;"
          :title="intResult"
          :type="intResult.includes('完整') ? 'success' : 'error'"
          show-icon :closable="false" />
      </el-tab-pane>

      <!-- Flatness -->
      <el-tab-pane label="平整度检测" name="flatness">
        <p style="color:#909399; margin-bottom:16px;">上传玻璃幕墙照片，检测水平和垂直方向的平整度。</p>
        <el-upload drag :auto-upload="false" :show-file-list="false" accept="image/*" @change="onFlatFileChange">
          <el-icon :size="40"><UploadFilled /></el-icon>
          <div>拖拽图片到此处或 <em>点击上传</em></div>
        </el-upload>
        <div v-if="flatFile" style="margin:12px 0;"><el-tag>{{ flatFile.name }}</el-tag></div>
        <el-button type="primary" @click="doFlatness" :loading="flatLoading" style="margin-top:12px;">开始检测</el-button>
        <div v-if="flatResult" style="margin-top:20px;">
          <el-alert :title="flatResult.status" :type="flatResult.status === '玻璃平整' ? 'success' : 'warning'" show-icon :closable="false" />
          <el-row :gutter="16" style="margin-top:16px;">
            <el-col :span="8" v-if="flatResult.original">
              <el-card shadow="hover"><p style="font-weight:600; margin-bottom:8px;">原始图像</p>
                <el-image :src="flatResult.original" fit="contain" style="width:100%; height:200px;" />
              </el-card>
            </el-col>
            <el-col :span="8" v-if="flatResult.overlay">
              <el-card shadow="hover"><p style="font-weight:600; margin-bottom:8px;">叠加结果</p>
                <el-image :src="flatResult.overlay" fit="contain" style="width:100%; height:200px;" />
              </el-card>
            </el-col>
            <el-col :span="8" v-if="flatResult.marked">
              <el-card shadow="hover"><p style="font-weight:600; margin-bottom:8px;">标记图像</p>
                <el-image :src="flatResult.marked" fit="contain" style="width:100%; height:200px;" />
              </el-card>
            </el-col>
          </el-row>
        </div>
      </el-tab-pane>

      <!-- Sealant -->
      <el-tab-pane label="密封胶检测" name="sealant">
        <p style="color:#909399; margin-bottom:16px;">上传玻璃幕墙照片，检测密封胶边缘是否合格。</p>
        <el-upload drag :auto-upload="false" :show-file-list="false" accept="image/*" @change="onSealFileChange">
          <el-icon :size="40"><UploadFilled /></el-icon>
          <div>拖拽图片到此处或 <em>点击上传</em></div>
        </el-upload>
        <div v-if="sealFile" style="margin:12px 0;"><el-tag>{{ sealFile.name }}</el-tag></div>
        <el-button type="primary" @click="doSealant" :loading="sealLoading" style="margin-top:12px;">开始检测</el-button>
        <div v-if="sealResult" style="margin-top:20px;">
          <el-descriptions border :column="2">
            <el-descriptions-item label="行数">{{ sealResult.row }}</el-descriptions-item>
            <el-descriptions-item label="列数">{{ sealResult.col }}</el-descriptions-item>
            <el-descriptions-item label="不合格信息" :span="2">
              <el-tag type="danger" v-if="sealResult.badmessage">{{ sealResult.badmessage }}</el-tag>
              <el-tag type="success" v-else>全部合格</el-tag>
            </el-descriptions-item>
          </el-descriptions>
          <el-table :data="sealResult.messageList || []" border stripe style="margin-top:12px;">
            <el-table-column type="index" label="#" width="60" />
            <el-table-column prop="message" label="检测信息" v-if="typeof sealResult.messageList?.[0] === 'object'" />
            <el-table-column label="检测信息" v-else>
              <template #default="{ row }">{{ row }}</template>
            </el-table-column>
          </el-table>
        </div>
      </el-tab-pane>
    </el-tabs>
  </el-card>
</template>
