<template>
  <div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
    <div class="px-4 py-6 sm:px-0">
      <div class="bg-white overflow-hidden shadow rounded-lg">
        <div class="px-4 py-5 sm:p-6">
          <h1 class="text-3xl font-bold text-gray-900 mb-4">Welcome to Dashboard</h1>
          <div class="mt-4">
            <dl class="grid grid-cols-1 gap-5 sm:grid-cols-3">
              <div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
                <dt class="text-sm font-medium text-gray-500 truncate">Name</dt>
                <dd class="mt-1 text-lg font-semibold text-gray-900">{{ authStore.user?.name }}</dd>
              </div>
              <div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
                <dt class="text-sm font-medium text-gray-500 truncate">Email</dt>
                <dd class="mt-1 text-lg font-semibold text-gray-900">{{ authStore.user?.email }}</dd>
              </div>
              <div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
                <dt class="text-sm font-medium text-gray-500 truncate">Role</dt>
                <dd class="mt-1 text-lg font-semibold text-gray-900 capitalize">{{ authStore.user?.role }}</dd>
              </div>
            </dl>
          </div>
          <div class="mt-6">
            <h2 class="text-xl font-semibold text-gray-900 mb-2">Getting Started</h2>
            <ul class="list-disc list-inside space-y-2 text-gray-700">
              <li>Navigate to Products to manage inventory</li>
              <li v-if="authStore.isAdmin">Access Users page to manage user roles (Admin only)</li>
              <li>Your session is secured with Laravel Sanctum</li>
              <li>Built with Vue 3 + Pinia state management</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
</script>
