<template>
  <div class="form-container">
    <el-form 
      ref="userRef" 
      :model="form" 
      :rules="rules" 
      label-width="100px"
      class="custom-form"
    >
      <el-form-item label="手机号码：" prop="phonenumber">
        <el-input 
          v-model="form.phonenumber" 
          maxlength="11" 
          placeholder="请输入手机号码"
          class="custom-input"
        />
      </el-form-item>
      <el-form-item label="用户邮箱：" prop="email">
        <el-input 
          v-model="form.email" 
          maxlength="50" 
          placeholder="请输入邮箱地址"
          class="custom-input"
        />
      </el-form-item>
      <el-form-item class="form-actions">
        <el-button 
          type="primary" 
          @click="handleSubmit"
          class="submit-btn"
        >
          保存
        </el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup>
import {defineEmits, defineProps, ref, watch} from "vue";
import requestUtil,{getServerUrl} from "@/utils/request";
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import store from "@/store";
import Cookies from "js-cookie";
import {encrypt} from "@/utils/jsencrypt";
import qs from "qs";
import router from "@/router";

const props=defineProps(
    {
      user:{
        type:Object,
        default:()=>{},
        required:true
      }
    }
)

const form=ref({
  id:-1,
  phonenumber:'',
  email:''
})

const userRef=ref(null)

const rules = ref({
  email: [{ required: true, message: "邮箱地址不能为空", trigger: "blur" }, { type: "email", message: "请输入正确的邮箱地址", trigger: ["blur", "change"] }],
  phonenumber: [{ required: true, message: "手机号码不能为空", trigger: "blur" }, { pattern: /^1[3|4|5|6|7|8|9][0-9]\d{8}$/, message: "请输入正确的手机号码", trigger: "blur" }],
});

form.value=props.user;

const handleSubmit=()=>{

  userRef.value.validate(async (valid)=>{
    if(valid) {
      let result = await requestUtil.post("user/save", form.value);
      let data = result.data;
      if (data.code == 200) {
        ElMessage.success("执行成功！")
        store.commit("SET_USERINFO", form.value)
      }
    }
  })
}


</script>

<style lang="scss" scoped>
/* 保持原有容器样式不变 */
.form-container {
  padding: 20px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  max-width: 600px;
  margin: 0 auto;
}

.custom-form {
  ::v-deep .el-form-item {
    margin-bottom: 24px;
    
    &:last-child {
      margin-bottom: 0;
    }
  }
  
  ::v-deep .el-form-item__label {
    font-weight: 600;
    color: #333;
    padding-right: 15px;
  }
}

/* 输入框样式优化 - 核心修改 */
.custom-input {
  ::v-deep .el-input {
    /* 确保输入框宽度100%填充 */
    width: 100%;
    
    .el-input__inner {
      border-radius: 6px; /* 增大圆角 */
      border: 1px solid #dcdfe6;
      transition: all 0.3s ease; /* 平滑过渡 */
      padding: 12px 15px; /* 增加内边距 */
      height: 44px; /* 增加高度 */
      font-size: 15px; /* 增大字体 */
      background-color: #f9fafb; /* 添加浅灰背景 */
      box-shadow: inset 0 1px 2px rgba(0,0,0,0.05); /* 内阴影增加深度 */
      
      &::placeholder {
        color: #a8abb2; /* 占位符颜色 */
        font-weight: 400;
      }
      
      &:hover {
        border-color: #b1b4bb;
        background-color: #f5f6f7; /* 悬停状态背景 */
      }
      
      &:focus {
        border-color: var(--el-color-primary);
        box-shadow: 0 0 0 3px rgba(64, 158, 255, 0.15); /* 更明显的聚焦效果 */
        background-color: #fff; /* 聚焦时恢复白色背景 */
      }
    }
  }
}

/* 表单操作区域 */
.form-actions {
  margin-top: 25px;
  display: flex;
  justify-content: flex-end;
  padding-top: 15px;
  border-top: 1px solid #eee; /* 添加分割线 */
}

.submit-btn {
  width: 130px;
  height: 44px;
  border-radius: 6px;
  font-weight: 500;
  font-size: 15px;
  transition: all 0.3s;
  margin: auto;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(64, 158, 255, 0.25); /* 增强阴影效果 */
  }
}

/* 响应式调整 */
@media (max-width: 768px) {
  .form-container {
    padding: 15px;
  }
  
  ::v-deep .el-form-item__label {
    text-align: left;
    margin-bottom: 8px;
    display: block;
    width: 100% !important;
  }
  
  .custom-input {
    ::v-deep .el-input__inner {
      padding: 10px 12px;
      height: 42px;
    }
  }
}
</style>