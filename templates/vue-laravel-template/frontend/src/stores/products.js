import { defineStore } from 'pinia'
import axios from 'axios'

export const useProductStore = defineStore('products', {
  state: () => ({
    products: [],
    loading: false,
    error: null
  }),

  actions: {
    async fetchProducts() {
      this.loading = true
      this.error = null
      try {
        const response = await axios.get('/api/products')
        this.products = response.data
      } catch (error) {
        this.error = error.response?.data?.message || 'Failed to fetch products'
      } finally {
        this.loading = false
      }
    },

    async createProduct(productData) {
      const response = await axios.post('/api/products', productData)
      this.products.push(response.data)
      return response.data
    },

    async updateProduct(id, productData) {
      const response = await axios.put(`/api/products/${id}`, productData)
      const index = this.products.findIndex(p => p.id === id)
      if (index !== -1) {
        this.products[index] = response.data
      }
      return response.data
    },

    async deleteProduct(id) {
      await axios.delete(`/api/products/${id}`)
      this.products = this.products.filter(p => p.id !== id)
    }
  }
})
