import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token') || null
  }),

  getters: {
    isAuthenticated: (state) => !!state.token,
    isAdmin: (state) => state.user?.role === 'admin'
  },

  actions: {
    async register(name, email, password, passwordConfirmation) {
      const response = await axios.post('/api/register', {
        name,
        email,
        password,
        password_confirmation: passwordConfirmation
      })
      this.setAuth(response.data.user, response.data.token)
    },

    async login(email, password) {
      const response = await axios.post('/api/login', { email, password })
      this.setAuth(response.data.user, response.data.token)
    },

    async logout() {
      try {
        await axios.post('/api/logout')
      } finally {
        this.clearAuth()
      }
    },

    async checkAuth() {
      if (!this.token) return

      try {
        const response = await axios.get('/api/user')
        this.user = response.data
      } catch (error) {
        this.clearAuth()
      }
    },

    setAuth(user, token) {
      this.user = user
      this.token = token
      localStorage.setItem('token', token)
      axios.defaults.headers.common['Authorization'] = `Bearer ${token}`
    },

    clearAuth() {
      this.user = null
      this.token = null
      localStorage.removeItem('token')
      delete axios.defaults.headers.common['Authorization']
    }
  }
})

// Set token from localStorage on app initialization
const token = localStorage.getItem('token')
if (token) {
  axios.defaults.headers.common['Authorization'] = `Bearer ${token}`
}
