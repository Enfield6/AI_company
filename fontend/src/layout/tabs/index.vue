<template>
  <el-tabs
    v-model="editableTabsValue"
    type="card"
    class="demo-tabs"
    closable
    @tab-remove="removeTab"
    @tab-click="clickTab"
  >
    <el-tab-pane
      v-for="item in editableTabs"
      :key="item.name"
      :label="item.title"
      :name="item.name"
    >

    </el-tab-pane>
  </el-tabs>
</template>
<script  setup>
import { ref,watch } from 'vue'
import store from '@/store'
import {useRouter} from 'vue-router'
const router=useRouter()

const editableTabsValue = ref(store.state.editableTabsValue)
const editableTabs = ref(store.state.editableTabs)


const removeTab = (targetName) => {
  const tabs = editableTabs.value
  let activeName = editableTabsValue.value

  if(activeName==='/index'){
    return
  }

  if (activeName === targetName) {
    tabs.forEach((tab, index) => {
      if (tab.name === targetName) {
        const nextTab = tabs[index + 1] || tabs[index - 1]
        if (nextTab) {
          activeName = nextTab.name
        }
      }
    })
  }

  editableTabsValue.value = activeName
  editableTabs.value = tabs.filter((tab) => tab.name !== targetName)

  store.state.editableTabsValue=editableTabsValue.value
  store.state.editableTabs=editableTabs.value

  router.push({path:activeName})
}

const refreshTabs=()=>{
  editableTabsValue.value=store.state.editableTabsValue
  editableTabs.value=store.state.editableTabs
}

const clickTab=(target)=>{
  router.push({name:target.props.label})
}

watch(store.state,()=>{
  refreshTabs();
},{deep:true,immediate:true})

</script>
<style scoped>
/* 基础布局调整 */
.el-tabs {
  height: 48px; /* 微调高度更协调 */
  background-color: #f8fafc; /* 整体背景色统一 */
}

/* 卡片式标签页头部样式 */
.el-tabs--card > .el-tabs__header {
  margin: 0;
  border-bottom: none; /* 移除默认底部边框 */
}

.el-tabs--card > .el-tabs__header .el-tabs__nav {
  border: none; /* 移除容器边框 */
  border-radius: 4px 4px 0 0; /* 圆角仅作用于顶部 */
}

/* 单个标签项样式 */
.el-tabs__item {
  height: 48px !important; /* 固定高度 */
  line-height: 48px !important;
  padding: 0 20px !important;
  border-right: 1px solid #e4e7ed !important; /* 添加标签间分隔线 */
  transition: all 0.3s ease; /* 添加过渡动画 */
  font-weight: 500;
  color: #5a6c87; /* 非激活状态文字色 */
  background-color: #f0f2f5; /* 非激活背景色 */
}

/* 激活标签样式 */
.el-tabs__item.is-active {
  background-color: #ffffff !important; /* 激活标签背景 */
  color: #409eff !important; /* 激活文字色 */
  border-bottom: 2px solid #409eff !important; /* 底部指示条 */
  font-weight: 600;
}

/* 标签悬停效果 */
.el-tabs__item:not(.is-active):hover {
  background-color: #ebf4ff !important; /* 悬停浅蓝色背景 */
  color: #409eff !important; /* 悬停文字色 */
}

/* 关闭按钮样式 */
.el-tabs__item .el-icon-close {
  margin-left: 8px;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background-color: #c0c4cc;
  color: white !important;
  transition: background 0.3s;
}

.el-tabs__item .el-icon-close:hover {
  background-color: #f56c6c; /* 悬停红色 */
}

/* 内容区域微调 */
.el-tabs__content {
  padding: 16px !important; /* 减少内边距 */
  background-color: #ffffff; /* 内容区白色背景 */
}
</style>