<template>
  <div class="avatar-container">
    <el-form
      ref="formRef"
      :model="form"
      label-position="top"
      class="avatar-form"
    >
      <div class="upload-wrapper">
        <el-upload
          name="avatar"
          :headers="headers"
          class="avatar-uploader"
          :action="getServerUrl() + 'user/uploadImage'"
          :show-file-list="false"
          :on-success="handleAvatarSuccess"
          :before-upload="beforeAvatarUpload"
        >
          <!-- 头像预览区域 -->
          <div class="avatar-preview">
            <img v-if="imageUrl" :src="imageUrl" class="avatar" />
            <div v-else class="avatar-placeholder">
              <el-icon class="avatar-icon"><Plus /></el-icon>
              <span class="upload-text">点击上传头像</span>
            </div>
            
            <!-- 上传状态指示器 -->
            <div v-if="uploading" class="upload-overlay">
              <el-icon class="loading-icon"><Loading /></el-icon>
            </div>
          </div>
        </el-upload>
        
        <!-- 操作按钮组 -->
        <div class="action-buttons">
          <el-button 
            type="primary" 
            :loading="confirmLoading"
            @click="handleConfirm"
          >
            <template #icon><el-icon><Check /></el-icon></template>
            确认更换
          </el-button>
          
          <el-button 
            v-if="imageUrl !== initialImageUrl" 
            @click="resetAvatar"
          >
            <template #icon><el-icon><Refresh /></el-icon></template>
            重置
          </el-button>
        </div>
      </div>
      
      <!-- 提示信息 -->
      <div class="upload-tips">
        <el-text type="info">
          <el-icon><InfoFilled /></el-icon>
          支持 JPG/PNG 格式，文件小于 2MB
        </el-text>
      </div>
    </el-form>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from "vue";
import requestUtil, { getServerUrl } from "@/utils/request";
import { ElMessage } from 'element-plus'
import { Plus, Check, Refresh, InfoFilled, Loading } from '@element-plus/icons-vue'
import store from "@/store";

const props = defineProps({
  user: {
    type: Object,
    default: () => ({}),
    required: true
  }
});

const headers = ref({
  Authorization: store.getters.GET_TOKEN
});

const form = ref({
  id: -1,
  avatar: ''
});

const formRef = ref(null);
const imageUrl = ref("");
const initialImageUrl = ref(""); // 保存初始头像URL
const uploading = ref(false); // 上传状态
const confirmLoading = ref(false); // 确认按钮加载状态

// 初始化数据
onMounted(() => {
  form.value = { ...props.user };
  imageUrl.value = getServerUrl() + 'media/userAvatar/' + form.value.avatar;
  initialImageUrl.value = imageUrl.value; // 保存初始状态
});

const handleAvatarSuccess = (res) => {
  uploading.value = false;
  if (res && res.title) {
    imageUrl.value = getServerUrl() + 'media/userAvatar/' + res.title;
    form.value.avatar = res.title;
    ElMessage.success("头像上传成功");
  } else {
    ElMessage.error("头像上传失败，请重试");
  }
};

const beforeAvatarUpload = (file) => {
  const validTypes = ['image/jpeg', 'image/png'];
  const isImage = validTypes.includes(file.type);
  const isLt2M = file.size / 1024 / 1024 < 2;
  
  if (!isImage) {
    ElMessage.error('仅支持 JPG/PNG 格式图片');
    return false;
  }
  
  if (!isLt2M) {
    ElMessage.error('图片大小不能超过 2MB');
    return false;
  }
  
  uploading.value = true;
  return true;
};

const handleConfirm = async () => {
  try {
    confirmLoading.value = true;
    let result = await requestUtil.post("user/updateAvatar", form.value);
    let data = result.data;
    
    if (data.code == 200) {
      ElMessage.success("头像更换成功！");
      store.commit("SET_USERINFO", form.value);
      initialImageUrl.value = imageUrl.value; // 更新初始状态
    } else {
      ElMessage.error(data.errorInfo || "操作失败，请重试");
    }
  } catch (error) {
    ElMessage.error("网络错误，请稍后重试");
  } finally {
    confirmLoading.value = false;
  }
};

// 重置头像
const resetAvatar = () => {
  imageUrl.value = initialImageUrl.value;
  form.value.avatar = props.user.avatar;
  ElMessage.info("已重置为原头像");
};
</script>

<style scoped lang="scss">
.avatar-container {
  display: flex;
  justify-content: center;
  padding: 20px;
}

.avatar-form {
  width: 100%;
  max-width: 400px;
}

.upload-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
}

.avatar-uploader {
  :deep(.el-upload) {
    border-radius: 50%;
    transition: all 0.3s ease;
    
    &:hover {
      transform: scale(1.05);
      box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    }
  }
}

.avatar-preview {
  position: relative;
  width: 150px;
  height: 150px;
  border-radius: 50%;
  overflow: hidden;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  border: 3px solid #f0f2f5;
  transition: border-color 0.3s;
  
  &:hover {
    border-color: var(--el-color-primary-light-5);
  }
}

.avatar {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background: #f8f9fa;
  color: #8c939d;
  cursor: pointer;
  
  .avatar-icon {
    font-size: 36px;
    margin-bottom: 8px;
  }
  
  .upload-text {
    font-size: 14px;
    text-align: center;
  }
}

.upload-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(255, 255, 255, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  
  .loading-icon {
    font-size: 36px;
    color: var(--el-color-primary);
    animation: rotate 2s linear infinite;
  }
}

.action-buttons {
  display: flex;
  gap: 12px;
  margin-top: 10px;
}

.upload-tips {
  margin-top: 20px;
  text-align: center;
}

@keyframes rotate {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>