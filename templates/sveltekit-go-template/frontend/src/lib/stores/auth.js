import { writable } from 'svelte/store';
import axios from 'axios';

export const user = writable(null);

export async function register(email, username, password) {
	const response = await axios.post('/api/register', { email, username, password });
	return response.data;
}

export async function login(username, password) {
	const response = await axios.post('/api/login', { username, password }, { withCredentials: true });
	user.set(response.data);
	return response.data;
}

export async function logout() {
	await axios.post('/api/logout', {}, { withCredentials: true });
	user.set(null);
}

export async function checkAuth() {
	try {
		const response = await axios.get('/api/me', { withCredentials: true });
		user.set(response.data);
	} catch (error) {
		user.set(null);
	}
}
