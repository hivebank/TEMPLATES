<script>
	import '../app.css';
	import { onMount } from 'svelte';
	import { user, checkAuth } from '$lib/stores/auth';
	import Nav from '$lib/components/Nav.svelte';

	onMount(() => {
		checkAuth();
	});
</script>

<div class="min-h-screen bg-gray-50">
	{#if $user}
		<Nav />
	{/if}
	<main>
		<slot />
	</main>
</div>
