import request from './request'

export const login = (data) => {
  return request.post('/login', data)
}

export const register = (data) => {
  return request.post('/register', data)
}

export const logout = () => {
  return request.post('/logout')
}

export const getUserInfo = () => {
  return request.get('/user/info')
}

export const getNotes = () => {
  return request.get('/notes')
}

export const createNote = (data) => {
  return request.post('/notes', data)
}

export const updateNote = (noteId, data) => {
  return request.put(`/notes/${noteId}`, data)
}

export const deleteNote = (noteId) => {
  return request.delete(`/notes/${noteId}`)
}

export const getTodos = () => {
  return request.get('/todos')
}

export const createTodo = (data) => {
  return request.post('/todos', data)
}

export const updateTodo = (todoId, data) => {
  return request.put(`/todos/${todoId}`, data)
}

export const deleteTodo = (todoId) => {
  return request.delete(`/todos/${todoId}`)
}
