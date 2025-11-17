<template>
  <div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
    <div class="px-4 py-6 sm:px-0">
      <h1 class="text-3xl font-bold text-gray-900 mb-6">User Management</h1>

      <div v-if="error" class="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded mb-4">
        {{ error }}
      </div>

      <div v-if="loading" class="text-center py-8">Loading users...</div>

      <div v-else class="bg-white shadow overflow-hidden sm:rounded-md">
        <ul class="divide-y divide-gray-200">
          <li v-for="user in users" :key="user.id" class="px-6 py-4">
            <div class="flex items-center justify-between">
              <div class="flex-1">
                <h3 class="text-lg font-medium">{{ user.name }}</h3>
                <p class="text-sm text-gray-500">{{ user.email }}</p>
              </div>
              <div class="flex items-center gap-4">
                <span
                  :class="[
                    'px-3 py-1 rounded text-sm font-medium',
                    user.role === 'admin' ? 'bg-blue-100 text-blue-800' : 'bg-gray-100 text-gray-800'
                  ]"
                >
                  {{ user.role }}
                </span>
                <select
                  v-model="user.role"
                  @change="updateUserRole(user)"
                  class="border border-gray-300 rounded px-3 py-1 text-sm"
                >
                  <option value="user">User</option>
                  <option value="admin">Admin</option>
                </select>
              </div>
            </div>
          </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const users = ref([])
const loading = ref(false)
const error = ref('')

onMounted(() => {
  fetchUsers()
})

const fetchUsers = async () => {
  loading.value = true
  error.value = ''
  try {
    const response = await axios.get('/api/users')
    users.value = response.data
  } catch (err) {
    error.value = err.response?.data?.message || 'Failed to fetch users'
  } finally {
    loading.value = false
  }
}

const updateUserRole = async (user) => {
  try {
    await axios.put(`/api/users/${user.id}/role`, { role: user.role })
  } catch (err) {
    error.value = err.response?.data?.message || 'Failed to update user role'
    fetchUsers() // Reload to reset the select
  }
}
</script>
