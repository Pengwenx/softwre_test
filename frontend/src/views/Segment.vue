<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { segmentApi } from '../api'

const activeTab = ref('realtime')

// --- Realtime segmentation ---
const segFile = ref(null)
const segLoading = ref(false)
const segResults = ref(null)

function onSegFileChange(uploadFile) {
  segFile.value = uploadFile.raw
}

async function doSegment() {
  if (!segFile.value) { ElMessage.warning('请先选择图片'); return }
  segLoading.value = true
  segResults.value = null
  try {
    const { data } = await segmentApi.segSingleImage(segFile.value)
    segResults.value = data
    ElMessage.success(`分割完成，共 ${data.total} 个区域`)
  } catch (e) {
    ElMessage.error('分割失败: ' + (e.response?.data?.error || e.message))
  } finally {
    segLoading.value = false
  }
}

// --- Batch upload ---
const batchFiles = ref([])
const batchLoading = ref(false)
const batchResult = ref(null)

function onBatchChange(uploadFile) {
  batchFiles.value.push(uploadFile.raw)
}

async function doBatchUpload() {
  if (!batchFiles.value.length) { ElMessage.warning('请先选择图片'); return }
  batchLoading.value = true
  try {
    const { data } = await segmentApi.uploadBatchImage(batchFiles.value)
    batchResult.value = data
    ElMessage.success(`上传成功，批次 ID: ${data.batch_id}，共 ${data.images.length} 张`)
  } catch (e) {
    ElMessage.error('上传失败: ' + (e.response?.data?.error || e.message))
  } finally {
    batchLoading.value = false
  }
}

// --- DB segmentation ---
const dbImageId = ref('')
const dbSegLoading = ref(false)
const dbSegResult = ref(null)

async function doDbSeg() {
  if (!dbImageId.value) { ElMessage.warning('请输入图片ID'); return }
  dbSegLoading.value = true
  try {
    const { data } = await segmentApi.segImageFromDb(parseInt(dbImageId.value))
    dbSegResult.value = data
    ElMessage.success(data.message)
  } catch (e) {
    ElMessage.error(e.response?.data?.error || e.message)
  } finally {
    dbSegLoading.value = false
  }
}

// --- Query by date ---
const queryDate = ref('')
const dateLoading = ref(false)
const dateImages = ref([])

async function queryByDate() {
  if (!queryDate.value) { ElMessage.warning('请选择日期'); return }
  dateLoading.value = true
  try {
    const { data } = await segmentApi.getImagesAndSegmentsByDate(queryDate.value)
    dateImages.value = data.images || []
    ElMessage.success(`查询到 ${dateImages.value.length} 张图片`)
  } catch (e) {
    ElMessage.error(e.response?.data?.error || e.message)
  } finally {
    dateLoading.value = false
  }
}
</script>

<template>
  <el-card>
    <template #header>
      <span style="font-weight:600; font-size:16px;">
        <el-icon><PictureFilled /></el-icon> 图像分割系统
      </span>
      <el-tag type="success" style="margin-left:8px">端口 8080</el-tag>
    </template>

    <el-tabs v-model="activeTab">
      <!-- Tab 1: Realtime -->
      <el-tab-pane label="实时分割" name="realtime">
        <el-upload drag :auto-upload="false" :show-file-list="false" accept="image/*" @change="onSegFileChange">
          <el-icon :size="40"><UploadFilled /></el-icon>
          <div>拖拽图片到此处或 <em>点击上传</em></div>
        </el-upload>
        <div v-if="segFile" style="margin:12px 0;">
          <el-tag>{{ segFile.name }}</el-tag>
        </div>
        <el-button type="primary" @click="doSegment" :loading="segLoading" style="margin-top:12px;">
          开始分割
        </el-button>
        <div v-if="segResults" style="margin-top:20px;">
          <el-alert :title="`分割完成：共 ${segResults.total} 个区域`" type="success" show-icon :closable="false" />
          <div style="display:flex; flex-wrap:wrap; gap:12px; margin-top:16px;">
            <el-card v-for="(pic, i) in segResults.pictures" :key="i" shadow="hover" style="width:200px;">
              <el-image :src="pic" fit="contain" style="height:150px; width:100%;" />
              <div style="text-align:center; margin-top:8px;">
                <el-tag>{{ segResults.labels[i] }}</el-tag>
              </div>
            </el-card>
          </div>
        </div>
      </el-tab-pane>

      <!-- Tab 2: Batch Upload -->
      <el-tab-pane label="批量上传" name="batch">
        <el-upload drag multiple :auto-upload="false" :show-file-list="true" accept="image/*" @change="onBatchChange">
          <el-icon :size="40"><UploadFilled /></el-icon>
          <div>拖拽多张图片到此处或 <em>点击上传</em></div>
        </el-upload>
        <el-button type="primary" @click="doBatchUpload" :loading="batchLoading" style="margin-top:12px;">
          批量上传到数据库
        </el-button>
        <el-alert v-if="batchResult" style="margin-top:16px;"
          :title="`上传成功！批次 ID: ${batchResult.batch_id}，时间: ${batchResult.batch_time}，共 ${batchResult.images.length} 张图片`"
          type="success" show-icon :closable="false" />
      </el-tab-pane>

      <!-- Tab 3: DB Segment -->
      <el-tab-pane label="数据库图片分割" name="dbseg">
        <el-form inline>
          <el-form-item label="图片ID">
            <el-input v-model="dbImageId" placeholder="输入图片ID" style="width:200px;" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="doDbSeg" :loading="dbSegLoading">分割</el-button>
          </el-form-item>
        </el-form>
        <el-alert v-if="dbSegResult" style="margin-top:16px;"
          :title="dbSegResult.message" :type="dbSegResult.total ? 'success' : 'info'" show-icon :closable="false">
          <span v-if="dbSegResult.label_list">标签: {{ dbSegResult.label_list.join(', ') }}</span>
        </el-alert>
      </el-tab-pane>

      <!-- Tab 4: Query by Date -->
      <el-tab-pane label="按日期查询" name="datequery">
        <el-form inline>
          <el-form-item label="日期">
            <el-date-picker v-model="queryDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="queryByDate" :loading="dateLoading">查询</el-button>
          </el-form-item>
        </el-form>
        <div v-if="dateImages.length" style="margin-top:16px;">
          <el-card v-for="img in dateImages" :key="img.id" style="margin-bottom:16px;" shadow="hover">
            <div style="display:flex; gap:16px; align-items:start;">
              <el-image :src="img.image_url" fit="contain" style="width:200px; height:150px;" />
              <div>
                <p><strong>ID:</strong> {{ img.id }}</p>
                <p v-if="img.segments?.length"><strong>分割结果:</strong> {{ img.segments.length }} 片</p>
                <div v-if="img.segments?.length" style="display:flex; flex-wrap:wrap; gap:8px; margin-top:8px;">
                  <el-image v-for="(s, i) in img.segments" :key="i" :src="s" fit="contain" style="width:80px; height:80px; border:1px solid #eee; border-radius:4px;" />
                </div>
              </div>
            </div>
          </el-card>
        </div>
      </el-tab-pane>
    </el-tabs>
  </el-card>
</template>
