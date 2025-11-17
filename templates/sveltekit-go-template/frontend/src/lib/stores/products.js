import { writable } from 'svelte/store';
import axios from 'axios';

export const products = writable([]);

export async function fetchProducts() {
	const response = await axios.get('/api/products', { withCredentials: true });
	products.set(response.data);
}

export async function createProduct(productData) {
	const response = await axios.post('/api/products', productData, { withCredentials: true });
	products.update(items => [...items, response.data]);
	return response.data;
}

export async function updateProduct(id, productData) {
	const response = await axios.put(`/api/products/${id}`, productData, { withCredentials: true });
	products.update(items => items.map(item => item.id === id ? response.data : item));
	return response.data;
}

export async function deleteProduct(id) {
	await axios.delete(`/api/products/${id}`, { withCredentials: true });
	products.update(items => items.filter(item => item.id !== id));
}
