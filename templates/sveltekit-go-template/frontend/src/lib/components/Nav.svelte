<script>
	import { goto } from '$app/navigation';
	import { user, logout } from '$lib/stores/auth';

	async function handleLogout() {
		await logout();
		goto('/login');
	}
</script>

<nav class="bg-white shadow-lg">
	<div class="max-w-7xl mx-auto px-4">
		<div class="flex justify-between h-16">
			<div class="flex space-x-7">
				<div class="flex items-center">
					<a href="/" class="text-xl font-semibold text-gray-800">
						SvelteKit Go Template
					</a>
				</div>
				<div class="hidden md:flex items-center space-x-1">
					<a
						href="/"
						class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
					>
						Dashboard
					</a>
					<a
						href="/products"
						class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
					>
						Products
					</a>
					{#if $user?.role === 'admin'}
						<a
							href="/admin"
							class="py-4 px-2 text-gray-700 hover:text-blue-500 transition duration-300"
						>
							Admin
						</a>
					{/if}
				</div>
			</div>
			<div class="flex items-center space-x-3">
				<span class="text-gray-700">Hello, {$user?.username}</span>
				{#if $user?.role === 'admin'}
					<span class="px-2 py-1 text-xs bg-blue-500 text-white rounded">
						Admin
					</span>
				{/if}
				<button
					on:click={handleLogout}
					class="py-2 px-4 font-medium text-white bg-red-500 rounded hover:bg-red-600 transition duration-300"
				>
					Logout
				</button>
			</div>
		</div>
	</div>
</nav>
