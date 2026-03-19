<template>
  <el-menu
      active-text-color="#ffd04b"
      background-color="#2d3a4b"
      class="el-menu-vertical-demo"
      text-color="#fff"
      router
      :default-active="activeIndex"
  >
    <el-menu-item index="/index" @click="openTab({name:'首页',path:'/index'})">
      <el-icon><home-filled /></el-icon>
      <span>首页</span>
    </el-menu-item>
    <el-sub-menu :index="menu.path" v-for="menu in menuList">
      <template #title >
        <el-icon><svg-icon :icon="menu.icon" /></el-icon>
        <span>{{menu.name}}</span>
      </template>
      <el-menu-item :index="item.path" v-for="item in menu.children" @click="openTab(item)">
        <el-icon><svg-icon :icon="item.icon" /></el-icon>
        <span>{{item.name}}</span>
      </el-menu-item>
    </el-sub-menu>

  </el-menu>
</template>

<script setup>
import {HomeFilled,User,Tickets,Goods,DocumentAdd,Management,Setting,Edit,SwitchButton,Promotion} from '@element-plus/icons-vue'

import { ref ,watch} from 'vue'
import store from '@/store'
import { useRoute,useRouter } from 'vue-router'


const menuList = ref(store.getters.GET_MENULIST);

const openTab=(item)=>{
  store.commit('ADD_TABS',item)
}

const activeIndex=ref("/index")



watch(store.state,()=>{
  console.log("editableTabsValue="+store.state.editableTabsValue)
  activeIndex.value=store.state.editableTabsValue
},{deep:true,immediate:true})


</script>

<style lang="scss" scoped>
/* 1. 整体菜单容器优化 */
::v-deep .el-menu {
  border-right: none !important;
  transition: all 0.3s ease;
  background: linear-gradient(180deg, #2d3a4b 0%, #1a2330 100%);
  box-shadow: 3px 0 12px rgba(0, 0, 0, 0.25); // 增强阴影深度
}
/* 2. 一级菜单项美化 */
::v-deep .el-menu-item,
::v-deep .el-sub-menu__title {
  height: 56px !important;
  margin: 6px 12px;
  border-radius: 6px;
  transition: all 0.3s;
  
  .el-icon {
    margin-right: 12px;
    font-size: 18px;
    transition: transform 0.3s;
  }

  span {
    font-size: 15px;
    font-weight: 500;
    letter-spacing: 0.5px;
  }

  &:hover {
    background: rgba(255, 255, 255, 0.08) !important;
    transform: translateX(3px); // 悬停微移效果
  }
}

/* 3. 激活状态强化 */
::v-deep .el-menu-item.is-active {
  background: linear-gradient(90deg, rgba(255, 208, 75, 0.25) 0%, transparent 100%) !important;
  border-left: 3px solid #ffd04b;
  
  .el-icon {
    color: #ffd04b !important;
    transform: scale(1.1);
  }
  
  span {
    font-weight: 600;
    text-shadow: 0 0 8px rgba(255, 208, 75, 0.4);
  }
}

/* 4. 二级菜单卡片式设计 */
::v-deep .el-sub-menu {
  .el-menu--inline {
    background: rgba(35, 45, 65, 0.95) !important;
    border-radius: 8px;
    margin: 8px 0;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2); // 柔和阴影
    
    .el-menu-item {
      margin: 6px 10px;
      min-width: 160px;
      border-radius: 4px;
      
      &:hover {
        background: rgba(255, 208, 75, 0.15) !important;
      }
      
      &.is-active {
        background: rgba(255, 208, 75, 0.2) !important;
      }
    }
  }
  

}

/* 5. 图标悬浮提示效果 */
::v-deep .el-menu-item .el-icon,
::v-deep .el-sub-menu__title .el-icon {
  position: relative;
  
  &::after {
    content: attr(data-tooltip);
    position: absolute;
    left: 100%;
    top: 50%;
    transform: translate(10px, -50%);
    background: rgba(0, 0, 0, 0.7);
    color: white;
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 12px;
    white-space: nowrap;
    opacity: 0;
    transition: opacity 0.3s;
    pointer-events: none;
  }
  
  &:hover::after {
    opacity: 1;
  }
}
</style>
