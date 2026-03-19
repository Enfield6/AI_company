<template>
  <div class="chat-root">
    <!-- 顶部栏 -->
    <header class="chat-header">
      <div class="header-left">
        <el-avatar :size="44" class="header-avatar">
          <OfficeBuilding />
        </el-avatar>
        <span class="header-title">组织管理智能助手</span>
      </div>
      <el-button type="info" size="small" class="header-clear" @click="clearConversation" v-if="uploadedFiles.length > 0">
        <el-icon><Delete /></el-icon> 清空知识库
      </el-button>
    </header>
    <div class="brand-bar"></div>

    <!-- 主体区域 -->
    <main class="chat-main">
      <!-- 文件上传与知识库区 -->
      <section class="file-section">
        <div class="file-section-header">
          <el-avatar :size="36" class="file-logo">
            <FolderOpened />
          </el-avatar>
          <span class="file-section-title">组织知识库</span>
        </div>
        <div class="file-upload-box">
          <input 
            type="file" 
            multiple 
            accept=".pdf,.doc,.docx,.txt,.md"
            @change="handleFileSelect"
            ref="fileInput"
            style="display: none;"
          />
          <el-button type="primary" :icon="Upload" class="file-upload-btn" @click="$refs.fileInput.click()">
            上传文档
          </el-button>
          <span class="file-tip">上传规章制度、会议纪要、组织流程等文档，单文件 ≤ 10MB</span>
        </div>
        <transition-group name="fade-slide" tag="div" class="file-list">
          <div v-for="(file, idx) in selectedFiles" :key="'sel-' + idx" class="file-item selected">
            <el-icon class="file-icon"><Document /></el-icon>
            <span class="file-name">{{ file.name }}</span>
            <span class="file-size">{{ formatFileSize(file.size) }}</span>
            <el-button type="danger" size="small" circle @click="removeSelectedFile(idx)">
              <el-icon><Close /></el-icon>
            </el-button>
          </div>
        </transition-group>
        <transition name="fade-scale">
          <el-button 
            v-if="selectedFiles.length > 0"
            type="success"
            class="file-confirm-btn"
            :loading="uploading"
            @click="uploadFiles"
          >
            <el-icon><Upload /></el-icon> 确认上传
          </el-button>
        </transition>
        <transition-group name="fade-slide" tag="div" class="file-list uploaded">
          <div v-for="(file, idx) in uploadedFiles" :key="'up-' + idx" class="file-item uploaded">
            <el-icon class="file-icon"><Document /></el-icon>
            <span class="file-name">{{ file.name }}</span>
            <span class="file-size">{{ formatFileSize(file.size) }}</span>
            <el-button type="danger" size="small" circle @click="removeFile(idx)">
              <el-icon><Delete /></el-icon>
            </el-button>
          </div>
        </transition-group>
      </section>

      <!-- 聊天消息区 -->
      <section class="chat-section" ref="chatSection">
        <transition name="fade-scale">
          <template v-if="uploadedFiles.length === 0 && messages.length === 0">
            <div class="welcome-panel">
              <el-avatar :size="72" class="welcome-avatar">
                <UserFilled />
              </el-avatar>
              <h2>欢迎使用组织管理智能助手</h2>
              <p>我是您的企业知识与流程助手，支持上传公司文档、规章制度、会议纪要等，助力高效管理与协作。</p>
              <p class="welcome-tip">可直接对话或上传文档后进行智能问答</p>
            </div>
          </template>
          <template v-else>
            <div class="message-list">
              <transition-group name="msg-fade" tag="div">
                <div v-for="(msg, idx) in messages" :key="msg.timestamp + '-' + idx" :class="['msg-row', msg.role]">
                  <el-avatar :size="38" class="msg-avatar" :class="msg.role">
                    <component :is="msg.role === 'user' ? User : OfficeBuilding" />
                  </el-avatar>
                  <div class="msg-bubble" :class="msg.role" v-html="msg.content"></div>
                </div>
              </transition-group>
            </div>
          </template>
        </transition>
      </section>
    </main>

    <!-- 输入区 -->
    <footer class="chat-input-bar">
      <el-input
        v-model="newMessage"
        type="textarea"
        :rows="1"
        class="chat-input"
        placeholder="请输入您的问题，例如“如何发起部门会议？”"
        @keyup.enter.native="sendMessage"
        resize="none"
      />
      <transition name="fade-scale">
        <el-button
          v-show="!!newMessage.trim() && !isLoading"
          type="primary"
          class="send-btn"
          :loading="isLoading"
          @click="sendMessage"
        >
          <el-icon><Promotion /></el-icon>
        </el-button>
      </transition>
    </footer>
  </div>
</template>

<style lang="scss" scoped>
.chat-root {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #e9f0fb 100%);
  font-family: 'Segoe UI', 'PingFang SC', 'Hiragino Sans', Arial, sans-serif;
}

.brand-bar {
  height: 4px;
  background: linear-gradient(90deg, #409eff 0%, #67c23a 100%);
  width: 100%;
  box-shadow: 0 2px 8px rgba(64,158,255,0.08);
}

.chat-header {
  height: 68px;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  padding: 0 36px;
  z-index: 10;
  .header-left {
    display: flex;
    align-items: center;
    gap: 18px;
  }
  .header-avatar {
    background: #e3f2fd;
    color: #1976d2;
    box-shadow: 0 2px 8px rgba(64,158,255,0.10);
  }
  .header-title {
    font-size: 24px;
    font-weight: 700;
    color: #222;
    letter-spacing: 1px;
  }
  .header-clear {
    margin-left: auto;
    background: #fbeee6;
    color: #e67c3c;
    border: none;
    border-radius: 20px;
    font-size: 14px;
    transition: background 0.2s;
    &:hover {
      background: #ffe0c2;
    }
  }
}

.chat-main {
  display: flex;
  flex-direction: row;
  flex: 1;
  min-height: 0;
  overflow: hidden;
  @media (max-width: 900px) {
    flex-direction: column;
  }
}

.file-section {
  width: 340px;
  min-width: 220px;
  background: #fff;
  border-right: 1.5px solid #e3e8ee;
  padding: 36px 22px 0 22px;
  box-shadow: 2px 0 8px rgba(0,0,0,0.02);
  display: flex;
  flex-direction: column;
  gap: 22px;
  @media (max-width: 900px) {
    width: 100%;
    min-width: 0;
    border-right: none;
    border-bottom: 1.5px solid #e3e8ee;
    box-shadow: none;
    padding: 20px 10px 0 10px;
  }
  .file-section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 2px;
    .file-logo {
      background: #e8f5e9;
      color: #67c23a;
      box-shadow: 0 2px 8px rgba(103,194,58,0.10);
    }
    .file-section-title {
      font-size: 18px;
      font-weight: 600;
      color: #1976d2;
      letter-spacing: 1px;
    }
  }
  .file-upload-box {
    display: flex;
    align-items: center;
    gap: 12px;
    .file-upload-btn {
      border-radius: 20px;
      font-weight: 500;
      background: linear-gradient(90deg, #409eff 60%, #67c23a 100%);
      color: #fff;
      border: none;
      box-shadow: 0 2px 8px rgba(64,158,255,0.08);
      transition: box-shadow 0.2s, transform 0.2s;
      &:hover {
        box-shadow: 0 4px 16px rgba(64,158,255,0.16);
        transform: translateY(-2px) scale(1.04);
      }
    }
    .file-tip {
      color: #909399;
      font-size: 12px;
      margin-left: 8px;
    }
  }
  .file-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-top: 8px;
    .file-item {
      display: flex;
      align-items: center;
      background: #f6fafd;
      border-radius: 14px;
      padding: 10px 16px;
      box-shadow: 0 1px 4px rgba(64,158,255,0.04);
      font-size: 15px;
      .file-icon {
        color: #409eff;
        font-size: 20px;
        margin-right: 8px;
      }
      .file-name {
        flex: 1;
        font-weight: 500;
        color: #222;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .file-size {
        color: #909399;
        font-size: 13px;
        margin-right: 8px;
      }
      .el-button {
        opacity: 0.7;
        transition: opacity 0.2s, transform 0.2s;
        &:hover { opacity: 1; transform: scale(1.1); }
      }
      &.selected {
        background: #e3f2fd;
      }
      &.uploaded {
        background: #e8f5e9;
        .file-icon { color: #67c23a; }
      }
    }
  }
  .file-confirm-btn {
    margin-top: 8px;
    width: 100%;
    border-radius: 20px;
    font-weight: 500;
    background: linear-gradient(90deg, #67c23a 60%, #409eff 100%);
    color: #fff;
    border: none;
    box-shadow: 0 2px 8px rgba(103,194,58,0.08);
    transition: box-shadow 0.2s, transform 0.2s;
    &:hover {
      box-shadow: 0 4px 16px rgba(103,194,58,0.16);
      transform: translateY(-2px) scale(1.04);
    }
  }
}

.chat-section {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: transparent;
  padding: 0 0 100px 0;
  overflow-y: auto;
  position: relative;
  @media (max-width: 900px) {
    min-height: 320px;
    padding: 0 0 120px 0;
  }
  .welcome-panel {
    margin: 90px auto 0 auto;
    text-align: center;
    color: #909399;
    .welcome-avatar {
      background: linear-gradient(135deg, #409eff 60%, #67c23a 100%);
      color: #fff;
      margin-bottom: 18px;
      box-shadow: 0 4px 24px rgba(64,158,255,0.10);
    }
    h2 {
      font-size: 26px;
      font-weight: 700;
      color: #1976d2;
      margin-bottom: 10px;
    }
    p {
      font-size: 16px;
      margin: 6px 0;
    }
    .welcome-tip {
      color: #67c23a;
      font-size: 14px;
      margin-top: 10px;
    }
  }
  .message-list {
    display: flex;
    flex-direction: column;
    gap: 22px;
    padding: 36px 0 0 0;
    .msg-row {
      display: flex;
      align-items: flex-end;
      gap: 14px;
      margin-bottom: 2px;
      &.user {
        flex-direction: row-reverse;
        .msg-bubble {
          background: linear-gradient(135deg, #409eff 60%, #67c23a 100%);
          color: #fff;
          border-bottom-right-radius: 12px;
          border-top-left-radius: 22px;
          border-top-right-radius: 22px;
          border-bottom-left-radius: 22px;
          box-shadow: 0 2px 12px rgba(64,158,255,0.10);
        }
        .msg-avatar {
          background: #e3f2fd;
          color: #1976d2;
        }
      }
      &.assistant, &.system {
        .msg-bubble {
          background: #fff;
          color: #222;
          border-bottom-left-radius: 12px;
          border-top-left-radius: 22px;
          border-top-right-radius: 22px;
          border-bottom-right-radius: 22px;
          box-shadow: 0 2px 12px rgba(103,194,58,0.10);
          border: 1.5px solid #e3e8ee;
          position: relative;
        }
        .msg-bubble.assistant::before {
          content: '';
          position: absolute;
          left: -6px;
          top: 18px;
          width: 4px;
          height: 32px;
          background: linear-gradient(180deg, #409eff 0%, #67c23a 100%);
          border-radius: 2px;
          opacity: 0.18;
        }
        .msg-avatar {
          background: #e8f5e9;
          color: #67c23a;
        }
      }
      .msg-avatar {
        flex-shrink: 0;
        margin-bottom: 2px;
        box-shadow: 0 2px 8px rgba(64,158,255,0.10);
        transition: transform 0.2s;
        &:hover { transform: scale(1.08); }
      }
      .msg-bubble {
        max-width: 70vw;
        min-width: 54px;
        padding: 16px 24px;
        font-size: 16px;
        line-height: 1.8;
        word-break: break-word;
        transition: background 0.2s, box-shadow 0.2s;
        border: 1.5px solid transparent;
      }
    }
  }
}

.chat-input-bar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fff;
  box-shadow: 0 -2px 12px rgba(64,158,255,0.08);
  display: flex;
  align-items: flex-end;
  gap: 14px;
  padding: 20px 36px 20px 36px;
  z-index: 100;
  @media (max-width: 900px) {
    padding: 10px 8px 10px 8px;
  }
  .chat-input {
    flex: 1;
    border-radius: 22px;
    .el-textarea__inner {
      border-radius: 22px !important;
      padding: 16px 24px !important;
      font-size: 16px;
      background: #f8fafc !important;
      border: 1.5px solid #e3e8ee !important;
      transition: border 0.2s;
      resize: none;
      min-height: 48px;
      max-height: 120px;
    }
    .el-textarea__inner:focus {
      border-color: #409eff !important;
      box-shadow: 0 2px 8px rgba(64,158,255,0.10) !important;
    }
  }
  .send-btn {
    border-radius: 50%;
    width: 54px;
    height: 54px;
    min-width: 54px;
    min-height: 54px;
    background: linear-gradient(135deg, #67c23a 60%, #409eff 100%);
    color: #fff;
    font-size: 24px;
    border: none;
    box-shadow: 0 2px 12px rgba(103,194,58,0.10);
    display: flex;
    align-items: center;
    justify-content: center;
    transition: box-shadow 0.2s, transform 0.2s;
    &:hover {
      box-shadow: 0 4px 18px rgba(103,194,58,0.16);
      transform: scale(1.12);
    }
    &:active {
      transform: scale(0.96);
    }
    .el-icon {
      color: #fff !important;
      font-size: 24px;
    }
  }
}

// 动画
.fade-slide-enter-active, .fade-slide-leave-active {
  transition: all 0.35s cubic-bezier(.55,0,.1,1);
}
.fade-slide-enter-from, .fade-slide-leave-to {
  opacity: 0;
  transform: translateY(24px);
}

.fade-scale-enter-active, .fade-scale-leave-active {
  transition: all 0.28s cubic-bezier(.55,0,.1,1);
}
.fade-scale-enter-from, .fade-scale-leave-to {
  opacity: 0;
  transform: scale(0.92);
}

.msg-fade-enter-active, .msg-fade-leave-active {
  transition: all 0.25s cubic-bezier(.55,0,.1,1);
}
.msg-fade-enter-from, .msg-fade-leave-to {
  opacity: 0;
  transform: translateY(28px);
}
</style>

<script setup>
import {marked} from './marked.min.js';
import { ref } from 'vue';
import httpService from '@/utils/request';
import { Avatar, User, Upload, Document, InfoFilled, Delete, Close, Promotion, OfficeBuilding, FolderOpened, UserFilled } from '@element-plus/icons-vue';
import { ElMessage } from 'element-plus';
marked.setOptions({
  breaks: true,
  gfm: true,
  sanitize: true,
});
// 响应式数据
const newMessage = ref('');
const messages = ref([]);
const isLoading = ref(false);

// 文件上传相关数据
const uploading = ref(false);
const selectedFiles = ref([]);
const uploadedFiles = ref([]);
const currentKbId = ref(null);
const conversationId = ref(null);



// 文件选择处理
const handleFileSelect = (event) => {
  const files = Array.from(event.target.files);
  console.log('选择的文件:', files);
  
  // 验证文件
  const validFiles = files.filter(file => {
    const isValidType = /\.(pdf|doc|docx|txt|md)$/i.test(file.name);
    const isLt10M = file.size / 1024 / 1024 < 10;
    
    if (!isValidType) {
      ElMessage.error(`文件 ${file.name} 格式不支持，只能上传 PDF、Word、TXT、Markdown 格式`);
      return false;
    }
    
    if (!isLt10M) {
      ElMessage.error(`文件 ${file.name} 过大，不能超过 10MB`);
      return false;
    }
    
    return true;
  });
  
  if (validFiles.length > 0) {
    selectedFiles.value = [...selectedFiles.value, ...validFiles];
    ElMessage.success(`已选择 ${validFiles.length} 个文件`);
  }
  
  // 清空input的值，允许重复选择同一文件
  event.target.value = '';
};



// 文件上传成功处理
const handleUploadSuccess = async (response, file) => {
  try {
    console.log('处理上传响应:', response);
    
    // 解析星火知识库API的响应格式
    const result = response.data || response;
    console.log('解析结果:', result);
    
    if (result.code === 200) {
      // 保存kb_id
      currentKbId.value = result.kb_id;
      
      uploadedFiles.value.push({
        name: result.file_name || file.name,
        kbId: result.kb_id,
        fileId: result.file_id,
        size: file.size
      });
      
      ElMessage.success(`文件 ${file.name} 上传成功，已添加到知识库`);
      
      // 添加系统消息显示上传的文件
      messages.value.push({
        content: `已上传文件: ${result.file_name || file.name}，已添加到知识库，现在可以开始基于知识库的对话了`,
        role: 'system',
        timestamp: new Date().getTime()
      });
      
    } else {
      ElMessage.error(result.error || `文件 ${file.name} 上传失败`);
    }
  } catch (error) {
    console.error('解析上传响应失败:', error);
    ElMessage.error(`文件 ${file.name} 上传失败，请重试`);
  }
};



// 上传文件
const uploadFiles = async () => {
  if (selectedFiles.value.length === 0) {
    ElMessage.warning('请先选择文件');
    return;
  }
  
  uploading.value = true;
  
  try {
    for (const file of selectedFiles.value) {
      const formData = new FormData();
      formData.append('file', file);
      
      console.log('正在上传文件:', file.name);
      
      const response = await httpService.post('/user/uploadFile', formData, {
        headers: {
          'Authorization': 'Bearer ' + localStorage.getItem('token'),
          'Content-Type': 'multipart/form-data'
        }
      });
      
      console.log('上传响应:', response);
      
      // 处理上传响应
      await handleUploadSuccess(response, file);
    }
    
    // 上传完成后清空选择列表
    selectedFiles.value = [];
    ElMessage.success('所有文件上传完成');
    
  } catch (error) {
    console.error('上传失败:', error);
    ElMessage.error('文件上传失败，请重试');
  } finally {
    uploading.value = false;
  }
};

// 移除已选择的文件
const removeSelectedFile = (index) => {
  selectedFiles.value.splice(index, 1);
  ElMessage.success('已移除文件');
};

// 删除文件
const removeFile = (index) => {
  ElMessage.success('文件已删除');
  uploadedFiles.value.splice(index, 1);
  
  // 如果删除了所有文件，清空知识库相关状态但保留聊天记录
  if (uploadedFiles.value.length === 0) {
    currentKbId.value = null;
    ElMessage.info('已删除所有文件，现在可以进行纯文本对话');
  }
};

// 清除知识库
const clearConversation = () => {
  messages.value = [];
  conversationId.value = null;
  currentKbId.value = null;
  uploadedFiles.value = [];
  ElMessage.success('知识库已清除，可以开始新的对话');
};

// 格式化文件大小
const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 Bytes';
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
};

// 生成UUID
const generateUUID = () => {
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
    const r = Math.random() * 16 | 0;
    const v = c == 'x' ? r : (r & 0x3 | 0x8);
    return v.toString(16);
  });
};

// 发送消息
const sendMessage = async () => {
  if (!newMessage.value.trim() || isLoading.value) return;

  try {
    isLoading.value = true;
    
    // 添加用户消息
    messages.value.push({
      content: newMessage.value,
      role: 'user',
      timestamp: new Date().getTime()
    });

    const prompt = newMessage.value;
    newMessage.value = '';

    // 检查是否有上传的文件（可选）
    // 如果没有文件，可以进行纯文本对话
    
    // 构建星火知识库API的请求参数
    const requestData = {
      prompt: prompt,
      conversation_id: conversationId.value || generateUUID()
    };
    
    // 如果有知识库ID，添加到请求中
    if (currentKbId.value) {
      requestData.kb_id = currentKbId.value;
    }
    
    // 保存会话ID
    if (!conversationId.value) {
      conversationId.value = requestData.conversation_id;
    }
    
    // 发送请求到星火知识库API
    const response = await httpService.post('/user/chat', requestData, {
      headers: {
        'Authorization': 'Bearer ' + localStorage.getItem('token'),
        'Content-Type': 'application/json'
      }
    });

    // 解析星火知识库API响应
    const result = response.data;
    
    if (result.code === 200) {
      const aiResponse = result.response;
      const parsedAnswer = marked.parse(aiResponse);
      
      messages.value.push({
        content: parsedAnswer,
        role: 'assistant',
        timestamp: new Date().getTime()
      });
      
      // 更新会话ID
      if (result.conversation_id) {
        conversationId.value = result.conversation_id;
      }
    } else {
      throw new Error(result.error || '对话失败');
    }

  } catch (error) {
    console.error('请求失败:', error);
    
    // 根据错误类型显示不同的提示
    let errorMessage = '请求失败，请稍后重试';
    
    if (error.message) {
      if (error.message.includes('配额限制') || error.message.includes('quota')) {
        errorMessage = 'API配额已用完，请稍后再试';
      } else if (error.message.includes('网络超时') || error.message.includes('timeout')) {
        errorMessage = '网络超时，请检查网络连接';
      }
    }
    
    messages.value.push({
      content: errorMessage,
      role: 'assistant',
      timestamp: new Date().getTime()
    });
  } finally {
    isLoading.value = false;
  }
};
// 在<script setup>中添加

</script>
