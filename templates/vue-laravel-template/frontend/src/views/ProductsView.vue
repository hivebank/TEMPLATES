<template>
  <div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
    <div class="px-4 py-6 sm:px-0">
      <div class="flex justify-between items-center mb-6">
        <h1 class="text-3xl font-bold text-gray-900">Products</h1>
        <button
          @click="openCreateModal"
          class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
        >
          Add Product
        </button>
      </div>

      <div v-if="productStore.error" class="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded mb-4">
        {{ productStore.error }}
      </div>

      <div v-if="productStore.loading" class="text-center py-8">
        Loading products...
      </div>

      <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div
          v-for="product in productStore.products"
          :key="product.id"
          class="bg-white shadow rounded-lg p-6"
        >
          <h3 class="text-xl font-semibold mb-2">{{ product.name }}</h3>
          <p class="text-gray-700 mb-2">{{ product.description }}</p>
          <div class="mb-2">
            <span class="text-lg font-bold text-green-600">${{ product.price }}</span>
          </div>
          <div class="text-sm text-gray-500 mb-4">
            Stock: {{ product.stock }} | By: {{ product.user?.name }}
          </div>
          <div class="flex gap-2">
            <button
              @click="openEditModal(product)"
              class="bg-yellow-500 hover:bg-yellow-700 text-white font-bold py-1 px-3 rounded text-sm"
            >
              Edit
            </button>
            <button
              @click="deleteProduct(product.id)"
              class="bg-red-500 hover:bg-red-700 text-white font-bold py-1 px-3 rounded text-sm"
            >
              Delete
            </button>
          </div>
        </div>
      </div>

      <!-- Modal -->
      <div
        v-if="showModal"
        class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full flex items-center justify-center"
        @click.self="closeModal"
      >
        <div class="bg-white p-8 rounded-lg shadow-xl w-full max-w-md">
          <h2 class="text-2xl font-bold mb-4">{{ editingProduct ? 'Edit' : 'Create' }} Product</h2>
          <form @submit.prevent="saveProduct">
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2">Name</label>
              <input
                v-model="form.name"
                type="text"
                required
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              />
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2">Description</label>
              <textarea
                v-model="form.description"
                required
                rows="3"
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              />
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2">Price</label>
              <input
                v-model="form.price"
                type="number"
                step="0.01"
                required
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              />
            </div>
            <div class="mb-4">
              <label class="block text-gray-700 text-sm font-bold mb-2">Stock</label>
              <input
                v-model="form.stock"
                type="number"
                required
                class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
              />
            </div>
            <div class="flex gap-2">
              <button
                type="submit"
                class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
              >
                Save
              </button>
              <button
                type="button"
                @click="closeModal"
                class="bg-gray-500 hover:bg-gray-700 text-white font-bold py-2 px-4 rounded"
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useProductStore } from '../stores/products'

const productStore = useProductStore()

const showModal = ref(false)
const editingProduct = ref(null)
const form = ref({
  name: '',
  description: '',
  price: '',
  stock: ''
})

onMounted(() => {
  productStore.fetchProducts()
})

const openCreateModal = () => {
  editingProduct.value = null
  form.value = { name: '', description: '', price: '', stock: '' }
  showModal.value = true
}

const openEditModal = (product) => {
  editingProduct.value = product
  form.value = { ...product }
  showModal.value = true
}

const closeModal = () => {
  showModal.value = false
  editingProduct.value = null
}

const saveProduct = async () => {
  try {
    if (editingProduct.value) {
      await productStore.updateProduct(editingProduct.value.id, form.value)
    } else {
      await productStore.createProduct(form.value)
    }
    closeModal()
  } catch (error) {
    console.error('Failed to save product:', error)
  }
}

const deleteProduct = async (id) => {
  if (!confirm('Are you sure you want to delete this product?')) return

  try {
    await productStore.deleteProduct(id)
  } catch (error) {
    console.error('Failed to delete product:', error)
  }
}
</script>
