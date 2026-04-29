<template>
  <div class="notes-container">
    <el-card>
      <template #header>
        <div class="header">
          <h2>我的笔记</h2>
          <div>
            <el-button @click="$router.push('/')">返回首页</el-button>
            <el-button type="primary" @click="showAddDialog">添加笔记</el-button>
          </div>
        </div>
      </template>
      
      <el-table :data="notes" style="width: 100%" v-loading="loading">
        <el-table-column prop="title" label="标题" width="200" />
        <el-table-column prop="content" label="内容" show-overflow-tooltip />
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="操作" width="150">
          <template #default="scope">
            <el-button size="small" @click="showEditDialog(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑笔记' : '添加笔记'" width="50%">
      <el-form :model="form" label-width="80px">
        <el-form-item label="标题">
          <el-input v-model="form.title" placeholder="请输入标题" />
        </el-form-item>
        <el-form-item label="内容">
          <el-input v-model="form.content" type="textarea" :rows="5" placeholder="请输入内容" />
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
import { getNotes, createNote, updateNote, deleteNote } from '../api'

const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const notes = ref([])
const currentId = ref(null)

const form = reactive({
  title: '',
  content: ''
})

const loadNotes = async () => {
  loading.value = true
  try {
    const res = await getNotes()
    if (res.code === 200) {
      notes.value = res.data
    }
  } catch (error) {
    console.error(error)
  } finally {
    loading.value = false
  }
}

const showAddDialog = () => {
  isEdit.value = false
  form.title = ''
  form.content = ''
  dialogVisible.value = true
}

const showEditDialog = (row) => {
  isEdit.value = true
  currentId.value = row.id
  form.title = row.title
  form.content = row.content
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!form.title || !form.content) {
    ElMessage.warning('标题和内容不能为空')
    return
  }
  
  submitLoading.value = true
  try {
    if (isEdit.value) {
      await updateNote(currentId.value, form)
      ElMessage.success('更新成功')
    } else {
      await createNote(form)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    await loadNotes()
  } catch (error) {
    console.error(error)
  } finally {
    submitLoading.value = false
  }
}

const handleDelete = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这条笔记吗？', '提示', {
      type: 'warning'
    })
    await deleteNote(id)
    ElMessage.success('删除成功')
    await loadNotes()
  } catch (error) {
    if (error !== 'cancel') {
      console.error(error)
    }
  }
}

onMounted(() => {
  loadNotes()
})
</script>

<style scoped>
.notes-container {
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
</style>
