<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use App\Models\User;
use App\Models\Product;
use Illuminate\Support\Facades\Hash;

class DatabaseSeeder extends Seeder
{
    public function run(): void
    {
        // Create admin user
        $admin = User::create([
            'name' => 'Admin User',
            'email' => 'admin@example.com',
            'password' => Hash::make('password'),
            'role' => 'admin',
        ]);

        // Create regular user
        $user = User::create([
            'name' => 'John Doe',
            'email' => 'user@example.com',
            'password' => Hash::make('password'),
            'role' => 'user',
        ]);

        // Create sample products
        $products = [
            [
                'name' => 'Laptop',
                'description' => 'High-performance laptop for developers',
                'price' => 1299.99,
                'stock' => 15,
            ],
            [
                'name' => 'Wireless Mouse',
                'description' => 'Ergonomic wireless mouse',
                'price' => 29.99,
                'stock' => 50,
            ],
            [
                'name' => 'Mechanical Keyboard',
                'description' => 'RGB mechanical keyboard',
                'price' => 149.99,
                'stock' => 30,
            ],
            [
                'name' => 'Monitor',
                'description' => '27-inch 4K monitor',
                'price' => 399.99,
                'stock' => 20,
            ],
            [
                'name' => 'Headphones',
                'description' => 'Noise-cancelling headphones',
                'price' => 249.99,
                'stock' => 25,
            ],
        ];

        foreach ($products as $productData) {
            Product::create([
                ...$productData,
                'user_id' => rand(0, 1) ? $admin->id : $user->id,
            ]);
        }
    }
}
