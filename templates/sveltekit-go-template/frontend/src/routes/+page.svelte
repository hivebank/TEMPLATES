<script>
	import { onMount } from 'svelte';
	import { goto } from '$app/navigation';
	import { user } from '$lib/stores/auth';

	onMount(() => {
		if (!$user) {
			goto('/login');
		}
	});
</script>

{#if $user}
	<div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
		<div class="px-4 py-6 sm:px-0">
			<div class="bg-white overflow-hidden shadow rounded-lg">
				<div class="px-4 py-5 sm:p-6">
					<h1 class="text-3xl font-bold text-gray-900 mb-4">Dashboard</h1>
					<div class="mt-4">
						<dl class="grid grid-cols-1 gap-5 sm:grid-cols-3">
							<div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
								<dt class="text-sm font-medium text-gray-500 truncate">Username</dt>
								<dd class="mt-1 text-lg font-semibold text-gray-900">{$user.username}</dd>
							</div>
							<div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
								<dt class="text-sm font-medium text-gray-500 truncate">Email</dt>
								<dd class="mt-1 text-lg font-semibold text-gray-900">{$user.email}</dd>
							</div>
							<div class="px-4 py-5 bg-gray-50 shadow rounded-lg overflow-hidden sm:p-6">
								<dt class="text-sm font-medium text-gray-500 truncate">Role</dt>
								<dd class="mt-1 text-lg font-semibold text-gray-900 capitalize">{$user.role}</dd>
							</div>
						</dl>
					</div>
					<div class="mt-6">
						<h2 class="text-xl font-semibold text-gray-900 mb-2">Getting Started</h2>
						<ul class="list-disc list-inside space-y-2 text-gray-700">
							<li>Navigate to Products to manage your items</li>
							{#if $user.role === 'admin'}
								<li>Access Admin Dashboard for user management</li>
							{/if}
							<li>Session-based authentication with Go Fiber</li>
							<li>Built with SvelteKit and PostgreSQL</li>
						</ul>
					</div>
				</div>
			</div>
		</div>
	</div>
{/if}
