<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { issApi } from '../api'

const imagePath = ref('')
const loading = ref(false)
const result = ref(null)

async function doProcess() {
  if (!imagePath.value) {
    ElMessage.warning('请输入图片路径')
    return
  }
  loading.value = true
  result.value = null
  try {
    const { data } = await issApi.processImage(imagePath.value)
    result.value = data.res
    ElMessage.success('检测完成')
  } catch (e) {
    ElMessage.error('检测失败: ' + (e.response?.data?.error || e.message))
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <el-card>
    <template #header>
      <span style="font-weight:600; font-size:16px;">
        <el-icon><Search /></el-icon> ISS 污渍检测系统
      </span>
      <el-tag style="margin-left:8px">端口 8081</el-tag>
    </template>

    <el-alert type="info" :closable="false" style="margin-bottom:20px;">
      <p>此系统使用 YOLO 模型检测图像中的 ISS 污渍区域。请输入服务器上的图片文件绝对路径。</p>
      <p style="margin-top:4px; color:#909399; font-size:12px;">
        示例路径: /Users/wx/Desktop/software-test/IntelligentCurtainWall-Integrated-System/ISSSegBackend/image.png
      </p>
    </el-alert>

    <el-form inline>
      <el-form-item label="图片路径" style="flex:1;">
        <el-input v-model="imagePath" placeholder="输入服务器上的图片绝对路径" clearable style="width:100%; min-width:400px;" />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="doProcess" :loading="loading">
          <el-icon><Search /></el-icon> 开始检测
        </el-button>
      </el-form-item>
    </el-form>

    <div v-if="result" style="margin-top:24px;">
      <el-alert title="检测完成" type="success" show-icon :closable="false" style="margin-bottom:16px;" />

      <template v-if="Array.isArray(result)">
        <el-row :gutter="16">
          <el-col :span="12" v-for="(item, i) in result" :key="i" style="margin-bottom:16px;">
            <el-card shadow="hover">
              <el-descriptions border :column="1" size="small">
                <el-descriptions-item label="区域编号">{{ i + 1 }}</el-descriptions-item>
                <el-descriptions-item v-for="(val, key) in item" :key="key" :label="key">
                  <template v-if="typeof val === 'string' && (val.endsWith('.png') || val.endsWith('.jpg'))">
                    <el-image :src="val" fit="contain" style="max-height:200px;" />
                  </template>
                  <template v-else-if="typeof val === 'number'">
                    {{ val.toFixed ? val.toFixed(2) : val }}
                  </template>
                  <template v-else>{{ val }}</template>
                </el-descriptions-item>
              </el-descriptions>
            </el-card>
          </el-col>
        </el-row>
      </template>
      <template v-else>
        <el-descriptions border :column="2">
          <el-descriptions-item v-for="(val, key) in result" :key="key" :label="key">
            {{ val }}
          </el-descriptions-item>
        </el-descriptions>
      </template>
    </div>
  </el-card>
</template>
