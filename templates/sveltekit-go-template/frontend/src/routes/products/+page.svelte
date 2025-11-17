<script>
	import { onMount } from 'svelte';
	import { products, fetchProducts, createProduct, updateProduct, deleteProduct } from '$lib/stores/products';

	let showModal = false;
	let editingProduct = null;
	let form = { name: '', description: '', price: '' };
	let error = '';

	onMount(() => {
		fetchProducts();
	});

	function openCreateModal() {
		editingProduct = null;
		form = { name: '', description: '', price: '' };
		showModal = true;
	}

	function openEditModal(product) {
		editingProduct = product;
		form = { ...product };
		showModal = true;
	}

	function closeModal() {
		showModal = false;
		editingProduct = null;
	}

	async function saveProduct() {
		try {
			if (editingProduct) {
				await updateProduct(editingProduct.id, form);
			} else {
				await createProduct(form);
			}
			closeModal();
		} catch (err) {
			error = 'Failed to save product';
		}
	}

	async function handleDelete(id) {
		if (!confirm('Are you sure you want to delete this product?')) return;
		await deleteProduct(id);
	}
</script>

<div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
	<div class="px-4 py-6 sm:px-0">
		<div class="flex justify-between items-center mb-6">
			<h1 class="text-3xl font-bold text-gray-900">Products</h1>
			<button
				on:click={openCreateModal}
				class="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
			>
				Add Product
			</button>
		</div>

		{#if error}
			<div class="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded mb-4">
				{error}
			</div>
		{/if}

		<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
			{#each $products as product}
				<div class="bg-white shadow rounded-lg p-6">
					<h3 class="text-xl font-semibold mb-2">{product.name}</h3>
					<p class="text-gray-700 mb-2">{product.description}</p>
					<div class="mb-2">
						<span class="text-lg font-bold text-green-600">${product.price}</span>
					</div>
					<div class="flex gap-2 mt-4">
						<button
							on:click={() => openEditModal(product)}
							class="bg-yellow-500 hover:bg-yellow-700 text-white font-bold py-1 px-3 rounded text-sm"
						>
							Edit
						</button>
						<button
							on:click={() => handleDelete(product.id)}
							class="bg-red-500 hover:bg-red-700 text-white font-bold py-1 px-3 rounded text-sm"
						>
							Delete
						</button>
					</div>
				</div>
			{/each}
		</div>

		{#if $products.length === 0}
			<div class="text-center text-gray-500 mt-8">
				No products yet. Create your first product!
			</div>
		{/if}
	</div>
</div>

{#if showModal}
	<div
		class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full flex items-center justify-center"
		on:click|self={closeModal}
	>
		<div class="bg-white p-8 rounded-lg shadow-xl w-full max-w-md">
			<h2 class="text-2xl font-bold mb-4">{editingProduct ? 'Edit' : 'Create'} Product</h2>
			<form on:submit|preventDefault={saveProduct}>
				<div class="mb-4">
					<label class="block text-gray-700 text-sm font-bold mb-2">Name</label>
					<input
						bind:value={form.name}
						type="text"
						required
						class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
					/>
				</div>
				<div class="mb-4">
					<label class="block text-gray-700 text-sm font-bold mb-2">Description</label>
					<textarea
						bind:value={form.description}
						required
						rows="3"
						class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:shadow-outline"
					/>
				</div>
				<div class="mb-4">
					<label class="block text-gray-700 text-sm font-bold mb-2">Price</label>
					<input
						bind:value={form.price}
						type="number"
						step="0.01"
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
						on:click={closeModal}
						class="bg-gray-500 hover:bg-gray-700 text-white font-bold py-2 px-4 rounded"
					>
						Cancel
					</button>
				</div>
			</form>
		</div>
	</div>
{/if}
