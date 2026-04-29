<template>
  <div class="home-container">
    <el-card>
      <template #header>
        <div class="header">
          <h2>首页</h2>
          <el-button type="danger" @click="handleLogout">退出登录</el-button>
        </div>
      </template>
      <div class="welcome">
        <h3>欢迎回来，{{ username }}!</h3>
        <el-divider />
        <div class="menu-cards">
          <el-card shadow="hover" class="menu-card" @click="$router.push('/notes')">
            <el-icon size="50"><Notebook /></el-icon>
            <h3>我的笔记</h3>
            <p>管理您的个人笔记</p>
          </el-card>
          <el-card shadow="hover" class="menu-card" @click="$router.push('/todos')">
            <el-icon size="50"><List /></el-icon>
            <h3>待办事项</h3>
            <p>管理您的任务清单</p>
          </el-card>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { logout } from '../api'

const router = useRouter()
const username = ref('')

onMounted(() => {
  const user = JSON.parse(sessionStorage.getItem('user'))
  if (user) {
    username.value = user.username
  } else {
    router.push('/login')
  }
})

const handleLogout = async () => {
  try {
    await logout()
    sessionStorage.removeItem('user')
    ElMessage.success('退出成功')
    router.push('/login')
  } catch (error) {
    sessionStorage.removeItem('user')
    router.push('/login')
  }
}
</script>

<style scoped>
.home-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header h2 {
  margin: 0;
}

.welcome {
  text-align: center;
}

.menu-cards {
  display: flex;
  gap: 20px;
  justify-content: center;
  margin-top: 30px;
}

.menu-card {
  width: 250px;
  cursor: pointer;
  text-align: center;
  transition: transform 0.3s;
}

.menu-card:hover {
  transform: translateY(-5px);
}

.menu-card h3 {
  margin: 15px 0 10px;
}

.menu-card p {
  color: #666;
  margin: 0;
}
</style>
