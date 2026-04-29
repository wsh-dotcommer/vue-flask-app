<template>
  <div class="todos-container">
    <el-card>
      <template #header>
        <div class="header">
          <h2>待办事项</h2>
          <div>
            <el-button @click="$router.push('/')">返回首页</el-button>
            <el-button type="primary" @click="showAddDialog">添加待办</el-button>
          </div>
        </div>
      </template>
      
      <div v-loading="loading">
        <el-empty v-if="todos.length === 0" description="暂无待办事项" />
        <div v-else class="todo-list">
          <el-card v-for="todo in todos" :key="todo.id" class="todo-item" :class="{ completed: todo.completed }">
            <div class="todo-content">
              <el-checkbox v-model="todo.completed" @change="handleToggleComplete(todo)" />
              <span class="todo-title" :class="{ done: todo.completed }">{{ todo.title }}</span>
              <span class="todo-time">{{ todo.created_at }}</span>
            </div>
            <div class="todo-actions">
              <el-button size="small" type="danger" @click="handleDelete(todo.id)">删除</el-button>
            </div>
          </el-card>
        </div>
      </div>
    </el-card>

    <el-dialog v-model="dialogVisible" title="添加待办事项" width="40%">
      <el-form :model="form" label-width="80px">
        <el-form-item label="标题">
          <el-input v-model="form.title" placeholder="请输入待办事项" @keyup.enter="handleSubmit" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getTodos, createTodo, updateTodo, deleteTodo } from '../api'

const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const todos = ref([])

const form = reactive({
  title: ''
})

const loadTodos = async () => {
  loading.value = true
  try {
    const res = await getTodos()
    if (res.code === 200) {
      todos.value = res.data
    }
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const showAddDialog = () => {
  form.title = ''
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!form.title) {
    ElMessage.warning('标题不能为空')
    return
  }
  
  submitLoading.value = true
  try {
    await createTodo(form)
    ElMessage.success('创建成功')
    dialogVisible.value = false
    await loadTodos()
  } catch (error) {
    console.error(error)
  } finally {
    submitLoading.value = false
  }
}

const handleToggleComplete = async (todo) => {
  try {
    await updateTodo(todo.id, { completed: todo.completed })
  } catch (error) {
    todo.completed = !todo.completed
    console.error(error)
  }
}

const handleDelete = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这条待办事项吗？', '提示', {
      type: 'warning'
    })
    await deleteTodo(id)
    ElMessage.success('删除成功')
    await loadTodos()
  } catch (error) {
    if (error !== 'cancel') {
      console.error(error)
    }
  }
}

onMounted(() => {
  loadTodos()
})
</script>

<style scoped>
.todos-container {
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

.todo-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.todo-item {
  transition: all 0.3s;
}

.todo-item.completed {
  opacity: 0.6;
}

.todo-content {
  display: flex;
  align-items: center;
  gap: 15px;
}

.todo-title {
  flex: 1;
  font-size: 16px;
}

.todo-title.done {
  text-decoration: line-through;
  color: #999;
}

.todo-time {
  color: #999;
  font-size: 12px;
}

.todo-actions {
  display: flex;
  gap: 5px;
}
</style>
