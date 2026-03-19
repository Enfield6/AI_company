<template>
  <div class="container">
    <el-button type="primary" @click="handleAdd">新增部门</el-button>
    
    <el-table :data="tableData" style="width: 100%; margin-top: 20px">
      <el-table-column prop="name" label="部门名称" width="180" />
      <el-table-column prop="code" label="部门编码" />
      <el-table-column prop="leader" label="部门负责人" />
      <el-table-column label="操作" width="200">
        <template #default="scope">
          <el-button size="small" @click="handleEdit(scope.row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(scope.row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="30%">
      <el-form :model="formData" :rules="rules" label-width="80px">
        <el-form-item label="部门名称" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-form-item label="部门编码" prop="code">
          <el-input v-model="formData.code" />
        </el-form-item>
        <el-form-item label="负责人" prop="leader">
          <el-input v-model="formData.leader" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleConfirm">确认</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'

// 模拟数据
const tableData = reactive([
  { id: 1, name: '技术部', code: 'TECH', leader: '张三' },
  { id: 2, name: '市场部', code: 'MKT', leader: '李四' },
  { id: 3, name: '人事部', code: 'MKRT', leader: '王五' },
  { id: 4, name: '宣传部', code: 'MKR', leader: '李四' }
])

const dialogVisible = ref(false)
const dialogTitle = ref('')
const formData = reactive({
  id: null,
  name: '',
  code: '',
  leader: ''
})

const rules = reactive({
  name: [{ required: true, message: '请输入部门名称', trigger: 'blur' }],
  code: [{ required: true, message: '请输入部门编码', trigger: 'blur' }]
})

const handleAdd = () => {
  dialogTitle.value = '新增部门'
  Object.assign(formData, { id: null, name: '', code: '', leader: '' })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  dialogTitle.value = '编辑部门'
  Object.assign(formData, row)
  dialogVisible.value = true
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确认删除该部门？', '警告', {
    confirmButtonText: '确认',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    const index = tableData.findIndex(item => item.id === row.id)
    tableData.splice(index, 1)
    ElMessage.success('删除成功')
  })
}

const handleConfirm = () => {
  if (formData.id) {
    const index = tableData.findIndex(item => item.id === formData.id)
    tableData.splice(index, 1, { ...formData })
  } else {
    tableData.push({ ...formData, id: Date.now() })
  }
  dialogVisible.value = false
  ElMessage.success('操作成功')
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20px;
}

.el-table {
  margin-top: 20px;
}
</style>