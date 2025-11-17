<template>
  <nav class="bg-white shadow-lg">
    <div class="max-w-7xl mx-auto px-4">
      <div class="flex justify-between h-16">
        <div class="flex space-x-7">
          <div class="flex items-center">
            <router-link to="/" class="text-xl font-semibold text-gray-800">
              Vue Laravel Template
            </router-link>
          </div>
          <div class="hidden md:flex items-center space-x-1">
            <router-link
              to="/"
              class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
            >
              Dashboard
            </router-link>
            <router-link
              to="/products"
              class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
            >
              Products
            </router-link>
            <router-link
              v-if="authStore.isAdmin"
              to="/users"
              class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
            >
              Users
            </router-link>
          </div>
        </div>
        <div class="flex items-center space-x-3">
          <span class="text-gray-700">{{ authStore.user?.name }}</span>
          <span
            v-if="authStore.isAdmin"
            class="px-2 py-1 text-xs bg-blue-500 text-white rounded"
          >
            Admin
          </span>
          <button
            @click="handleLogout"
            class="py-2 px-4 font-medium text-white bg-red-500 rounded hover:bg-red-600 transition duration-300"
          >
            Logout
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const router = useRouter()

const handleLogout = async () => {
  await authStore.logout()
  router.push('/login')
}
</script>
