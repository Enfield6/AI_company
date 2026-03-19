<template>
  <div class="dashboard-container">
    <el-card class="welcome-card">
      <div class="header">
        <el-icon :size="60" color="#409EFF"><Opportunity /></el-icon>
        <h1>欢迎使用智能管理系统</h1>
      </div>
      
      <el-button 
        type="primary"
        @click="goToChat"
        class="ai-button"
      >
        <el-icon><ChatDotRound /></el-icon>
        开始AI智能对话
      </el-button>

      <div class="features">
        <div class="feature-item">
          <el-icon><Calendar /></el-icon>
          <h3>日程管理</h3>
          <p>智能安排每日工作计划</p>
        </div>
        <div class="feature-item">
          <el-icon><DataAnalysis /></el-icon>
          <h3>数据分析</h3>
          <p>实时可视化业务报表</p>
        </div>
      </div>
    </el-card>
  </div>
</template>

<style lang="scss" scoped>
.dashboard-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  padding: 40px;
  display: flex;
  justify-content: center;
  align-items: center;
}

.welcome-card {
  width: 800px;
  padding: 40px;
  border-radius: 20px;
  box-shadow: 0 12px 40px rgba(0,0,0,0.15);
  background: rgba(255,255,255,0.95);
  backdrop-filter: blur(10px);

  .header {
    text-align: center;
    margin-bottom: 40px;
    h1 {
      color: #2c3e50;
      font-size: 36px;
      margin: 20px 0;
      font-weight: 600;
      letter-spacing: 1px;
    }
  }
}

.ai-button {
  width: 100%;
  height: 60px;
  font-size: 18px;
  margin: 30px 0;
  border-radius: 12px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  
  &:hover {
    transform: scale(1.02);
    box-shadow: 0 8px 20px rgba(64,158,255,0.3);
  }
}

.features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 30px;
  margin-top: 40px;

  .feature-item {
    padding: 30px;
    background: rgba(255,255,255,0.9);
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    transition: all 0.3s;

    &:hover {
      transform: translateY(-5px);
      box-shadow: 0 8px 20px rgba(0,0,0,0.1);
    }

    .el-icon {
      font-size: 48px;
      color: #409EFF;
      margin-bottom: 15px;
      transition: transform 0.3s;
    }

    h3 {
      color: #2c3e50;
      margin: 15px 0;
      font-size: 20px;
    }

    p {
      color: #7f8c8d;
      font-size: 15px;
      line-height: 1.6;
    }
  }
}
</style>

<script setup>
import { useRouter } from 'vue-router';

const router = useRouter();
const goToChat = () => {
  router.push('/chat');
};
</script>

<script>

export default {
  name: "index"
};
</script>
