<template>
  <el-dropdown>
    <span class="el-dropdown-link">
      <el-avatar shape="square" :size="40" :src="squareUrl" />
      &nbsp;&nbsp;{{ currentUser.username }}&nbsp;<el-icon class="el-icon--right"><arrow-down /></el-icon>
    </span>

    <template #dropdown>
      <el-dropdown-menu>
         <el-dropdown-item>
          <router-link :to="{name:'个人中心'}">个人中心</router-link>
        </el-dropdown-item>
        <el-dropdown-item @click="logout">安全退出</el-dropdown-item>
      </el-dropdown-menu>
    </template>
  </el-dropdown>

</template>

<script setup>
import { ref } from 'vue'
import { useStore } from 'vuex'
import router from "@/router";
import requestUtil,{ getServerUrl } from '@/utils/request'
import { ArrowDown } from '@element-plus/icons-vue'


const store=useStore()

const currentUser=ref(store.getters.GET_USERINFO);
console.log("currentUser=",currentUser)
const squareUrl=ref(getServerUrl()+'media/userAvatar/'+currentUser.value.avatar)

const logout=async ()=>{
    // sessionStorage.removeItem("menuList")
    // sessionStorage.removeItem("userInfo")
    // store.commit('SET_USERINFO',null)
    // store.commit('SET_MENULIST',null)
    // store.commit('SET_ROUTES_STATE',false)
    // store.commit("RESET_TABS");
    store.dispatch('logout')
    window.location.reload()
}
</script>

<style lang="scss" scoped>
.el-dropdown-link {
  cursor: pointer;
  color: var(--el-color-primary);
  display: flex;
  align-items: center;
  padding: 8px 12px; /* 添加内边距 */
  border-radius: 4px; /* 添加圆角 */
  transition: background-color 0.3s ease; /* 添加过渡效果 */

  &:hover {
    background-color: var(--el-color-primary-light-9); /* 鼠标悬停时的背景颜色 */
  }
}

.el-avatar {
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1); /* 添加阴影效果 */
}

.el-dropdown-menu {
  border: none; /* 去除边框 */
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1); /* 添加阴影效果 */
  border-radius: 4px; /* 添加圆角 */
}

.el-dropdown-item {
  padding: 8px 12px; /* 添加内边距 */
  transition: background-color 0.3s ease; /* 添加过渡效果 */

  &:hover {
    background-color: var(--el-color-primary-light-9); /* 鼠标悬停时的背景颜色 */
  }
}
</style>