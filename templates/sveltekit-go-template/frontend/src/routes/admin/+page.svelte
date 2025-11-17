<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { user } from '$lib/stores/auth';
	import axios from 'axios';

	let users = [];
	let loading = false;
	let error = '';

	onMount(() => {
		if ($user?.role !== 'admin') {
			goto('/');
			return;
		}
		fetchUsers();
	});

	async function fetchUsers() {
		loading = true;
		error = '';
		try {
			const response = await axios.get('/api/admin/users', { withCredentials: true });
			users = response.data;
		} catch (err) {
			error = err.response?.data?.error || 'Failed to fetch users';
		} finally {
			loading = false;
		}
	}
</script>

<div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
	<div class="px-4 py-6 sm:px-0">
		<h1 class="text-3xl font-bold text-gray-900 mb-6">Admin Dashboard - User Management</h1>

		{#if error}
			<div class="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded mb-4">
				{error}
			</div>
		{/if}

		{#if loading}
			<div class="text-center py-8">Loading users...</div>
		{:else}
			<div class="bg-white shadow overflow-hidden sm:rounded-md">
				<ul class="divide-y divide-gray-200">
					{#each users as usr}
						<li class="px-6 py-4">
							<div class="flex items-center justify-between">
								<div class="flex-1">
									<h3 class="text-lg font-medium">{usr.username}</h3>
									<p class="text-sm text-gray-500">{usr.email}</p>
								</div>
								<span
									class="px-3 py-1 rounded text-sm font-medium {usr.role === 'admin' ? 'bg-blue-100 text-blue-800' : 'bg-gray-100 text-gray-800'}"
								>
									{usr.role}
								</span>
							</div>
						</li>
					{/each}
				</ul>
			</div>
		{/if}
	</div>
</div>
