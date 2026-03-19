<template>
  <div class="app-container">
    <!-- 任务发布卡片 -->
    <el-card class="task-card">
      <template #header>
        <div class="card-header">
          <span>📋 任务发布台</span>
          <el-button type="primary" icon="DocumentChecked">发布新任务</el-button>
        </div>
      </template>

      <!-- 任务发布表单 -->
      <el-form :model="taskForm" label-width="100px">
        <el-form-item label="任务内容" required>
          <el-input
            v-model="taskForm.content"
            type="textarea"
            :rows="3"
            placeholder="请输入详细任务描述"
            show-word-limit
            maxlength="200"
          />
        </el-form-item>

        <el-row :gutter="20">
          <el-col :span="8">
            <el-form-item label="执行人" required>
              <el-select
                v-model="taskForm.assignees"
                multiple
                placeholder="请选择"
                style="width:100%"
              >
                <el-option
                  v-for="item in staffOptions"
                  :key="item.value"
                  :label="item.label"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
          </el-col>

          <el-col :span="8">
            <el-form-item label="截止时间" required>
              <el-date-picker
                v-model="taskForm.deadline"
                type="datetime"
                placeholder="选择日期时间"
                value-format="YYYY-MM-DD HH:mm"
                style="width:100%"
              />
            </el-form-item>
          </el-col>

          <el-col :span="8">
            <el-form-item label="任务备注">
              <el-input
                v-model="taskForm.remark"
                placeholder="可选填备注信息"
                clearable
              />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-card>

    <!-- 任务列表 -->
    <el-card class="task-list">
      <template #header>
        <div class="card-header">
          <span>📌 进行中任务 (3)</span>
          <el-input
            v-model="searchQuery"
            placeholder="搜索任务"
            style="width: 200px"
            suffix-icon="Search"
          />
        </div>
      </template>

      <el-table :data="taskList" style="width: 100%" stripe>
        <el-table-column prop="title" label="任务标题" width="180" />
        <el-table-column label="执行人" width="120">
          <template #default="scope">
            <el-tag
              v-for="name in scope.row.assignees"
              :key="name"
              type="info"
              effect="dark"
              size="small"
              class="name-tag"
            >
              {{ name }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="deadline" label="截止时间" width="180" />
        <el-table-column label="任务状态" width="120">
          <template #default="scope">
            <el-tag
              :type="statusType[scope.row.status]"
              effect="light"
              round
            >
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注信息" />
        <el-table-column label="操作" width="120">
          <template #default>
            <el-button type="primary" link icon="EditPen">编辑</el-button>
            <el-button type="danger" link icon="Delete">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
const taskForm = reactive({
  content: '',
  assignees: [],
  deadline: '',
  remark: ''
})

// 模拟数据
const staffOptions = [
  { value: '001', label: '张三' },
  { value: '002', label: '李四' },
  { value: '003', label: '王五' }
]

const taskList = ref([
  {
    title: '官网改版',
    assignees: ['张三', '李四'],
    deadline: '2024-03-25 18:00',
    status: '进行中',
    remark: '需要适配移动端'
  },
  {
    title: '用户调研',
    assignees: ['王五'],
    deadline: '2024-03-28 12:00',
    status: '待开始',
    remark: '重点收集付费用户反馈'
  }
])

const statusType = {
  '进行中': 'warning',
  '已完成': 'success',
  '待开始': 'info'
}
</script>

<style scoped>
.task-card {
  margin-bottom: 20px;
  border-radius: 8px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.name-tag {
  margin: 2px;
}

.task-list {
  border-radius: 8px;
}
</style>