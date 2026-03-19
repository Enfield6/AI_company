<template>
  <div class="navbar">
    <Breadcrumb />
    <div class="navbar-right">
      <Avatar />
    </div>
  </div>
</template>

<script setup>
import Breadcrumb from './components/breadcrumb.vue'
import Avatar from './components/avatar.vue'
</script>

<style lang="scss" scoped>
.navbar {
  width: 100%;
  height: 60px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%); /* 微调渐变背景 */
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05); /* 优化阴影透明度 */
  padding: 0 20px; /* 稍增加水平间距 */
  display: flex;
  align-items: center;
  box-sizing: border-box;
  position: relative;
  border-bottom: 1px solid #dee2e6; /* 添加细边框增强层次 */

  .navbar-right {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: flex-end;
    
    ::v-deep .navbar-item {
      display: inline-block;
      margin-left: 20px; /* 增加图标间距 */
      font-size: 20px; /* 微调图标尺寸 */
      color: #495057; /* 加深图标色 */
      transition: transform 0.2s; /* 添加过渡效果 */
      
      &:hover {
        color: #212529; /* 悬停加深 */
        transform: translateY(-2px); /* 悬停微移效果 */
      }
    }
  }
}
</style>