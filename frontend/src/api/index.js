import request from './request'

// ============ AccountManagement (port 8000) ============
export const accountApi = {
  login: (username, password) =>
    request.post('/api/account/login', { username, password }),

  sendCode: (email) =>
    request.post('/api/account/sendCode', { email }),

  validate: (email, password, code) =>
    request.post('/api/account/validate', { email, password, code }),

  getSubsysUser: (sysname) =>
    request.get('/api/account/getSubsysUser', { params: { sysname } }),

  getAllPermissions: () =>
    request.get('/api/account/super/getAllPermissions'),

  updatePermission: (data) =>
    request.post('/api/account/super/updatePermission', data),

  getPermissions: () =>
    request.get('/api/account/custom/getPermissions'),
}

// ============ SegmentBackend (port 8080) ============
export const segmentApi = {
  segSingleImage: (file) => {
    const fd = new FormData()
    fd.append('image', file)
    return request.post('/api/segment/seg_single_image/', fd)
  },

  uploadBatchImage: (files) => {
    const fd = new FormData()
    files.forEach((f) => fd.append('image', f))
    return request.post('/api/segment/upload_batch_image/', fd)
  },

  segImageFromDb: (imageId) =>
    request.post('/api/segment/seg_single_image_from_to_db/', { image_id: imageId }),

  getSegmentedImages: (imageId) =>
    request.post('/api/segment/get_segmented_images_for_image/', { image_id: imageId }),

  getImagesByDate: (date) =>
    request.post('/api/segment/get_all_image_of_certain_date/', { date }),

  getImagesAndSegmentsByDate: (date) =>
    request.post('/api/segment/get_all_image_and_segments_of_certain_date/', { date }),
}

// ============ FlatnessBackend (port 8280) ============
export const flatnessApi = {
  detectIntegrity: (file) => {
    const fd = new FormData()
    fd.append('photo', file)
    return request.post('/api/flatness/', fd)
  },

  detectFlatness: (file) => {
    const fd = new FormData()
    fd.append('photo', file)
    return request.post('/api/flatness/flat/', fd)
  },

  detectSealant: (file) => {
    const fd = new FormData()
    fd.append('photo', file)
    return request.post('/api/flatness/flatDetect/', fd)
  },
}

// ============ WindBackend (port 8180) ============
export const windApi = {
  getAllDevices: () =>
    request.get('/api/wind/device/all'),

  getDevice: (deviceId) =>
    request.get(`/api/wind/device/get/${deviceId}`),

  addDevice: (params) =>
    request.post('/api/wind/device/addDevice', null, { params }),

  deleteDevice: (deviceId) =>
    request.delete(`/api/wind/device/delete/${deviceId}`),

  modifyDevice: (deviceId, params) =>
    request.put(`/api/wind/device/modify/${deviceId}`, null, { params }),

  getHistoricalData: (params) =>
    request.get('/api/wind/monitor/historical-data/', { params }),

  getAbnormalData: (params) =>
    request.get('/api/wind/monitor/abnormal-data/', { params }),

  getWarnings: (params) =>
    request.get('/api/wind/monitor/warning/', { params }),
}

// ============ ISSSegBackend (port 8081) ============
export const issApi = {
  processImage: (imagePath) =>
    request.post('/api/iss/process_image', { image_path: imagePath }),
}
