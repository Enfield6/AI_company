<template>
  <el-icon><HomeFilled /></el-icon>
  <el-breadcrumb separator="/">
    <el-breadcrumb-item v-for="(item,index) in breadcrumbList" :key="index">
      <span class="redirect" v-if="parentName && index>0">{{parentName}}&nbsp;&nbsp;/&nbsp; </span>
      <span class="no-redirect" v-if="index==breadcrumbList.length-1">{{item.name}}</span>
      <span class="redirect" v-else >{{item.name}}</span>
    </el-breadcrumb-item>

  </el-breadcrumb>
</template>

<script setup>
import { ref,watch } from 'vue'
import { useRoute,useRouter } from 'vue-router'
import {HomeFilled} from '@element-plus/icons-vue'

const route=useRoute();
const router=useRouter();
const parentName=ref("")

const breadcrumbList=ref([]);

const handleRedirect=(path)=>{
  router.push(path)
}

const initBreadcrumbList=()=>{
  console.log("matched="+route.matched+"route.meta.parentName"+route.meta.parentName)
  breadcrumbList.value=route.matched;
  parentName.value=route.meta.parentName;
}

watch(route,()=>{
  initBreadcrumbList();
},{deep:true,immediate:true})

</script>

<style lang="scss" scoped>
.el-icon {
  font-size: 18px;
  color: #909399;
  margin-right: 8px;
  vertical-align: middle;
}

.el-breadcrumb {
  display: inline-flex;
  align-items: center;
  font-size: 14px;
}

.el-breadcrumb__item {
  display: flex;
  align-items: center;
}

.no-redirect {
  cursor: text;
  color: #303133;
  font-weight: 600;
}

.redirect {
  color: #606266;
  font-weight: 500;
  cursor: pointer;
  transition: color 0.3s ease;
  &:hover {
    color: #409eff;
  }
}

.el-breadcrumb__separator {
  margin: 0 8px;
  color: #c0c4cc;
}
</style>
