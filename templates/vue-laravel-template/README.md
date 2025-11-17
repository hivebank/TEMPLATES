# Vue + Laravel Template

A production-ready full-stack template with Vue 3 frontend, Laravel backend, Sanctum authentication, and role-based access control.

## Features

- **Frontend**: Vue 3 + Pinia + Tailwind CSS
- **Backend**: Laravel 10 with Sanctum
- **Authentication**: Laravel Sanctum API tokens
- **User Roles**: Admin and User roles with middleware
- **CRUD Operations**: Complete product management example
- **Database**: MySQL with migrations and seeders
- **Containerization**: Docker + Docker Compose
- **Testing**: PHPUnit tests included

## Project Structure

```
vue-laravel-template/
├── backend/
│   ├── app/
│   │   ├── Http/Controllers/   # API controllers
│   │   ├── Models/             # Eloquent models
│   │   ├── Policies/           # Authorization policies
│   │   └── Middleware/         # Custom middleware
│   ├── database/
│   │   ├── migrations/         # Database migrations
│   │   └── seeders/            # Database seeders
│   ├── routes/api.php
│   ├── tests/
│   └── composer.json
├── frontend/
│   ├── src/
│   │   ├── components/        # Vue components
│   │   ├── views/             # Page views
│   │   ├── stores/            # Pinia stores
│   │   └── router/            # Vue Router
│   └── package.json
└── docker-compose.yml
```

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Start all services
docker-compose up

# Access the application
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
```

### Manual Setup

#### Backend

```bash
cd backend

# Install dependencies
composer install

# Copy environment file
cp .env.example .env

# Generate application key
php artisan key:generate

# Run migrations
php artisan migrate

# Seed database
php artisan db:seed

# Start server
php artisan serve
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build
```

## Default Credentials

After seeding the database:

**Admin Account:**
- Email: admin@example.com
- Password: password

**Regular User:**
- Email: user@example.com
- Password: password

## API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `POST /api/login` - Login and get token
- `POST /api/logout` - Logout (requires auth)
- `GET /api/user` - Get current user (requires auth)

### Users (Admin only)
- `GET /api/users` - List all users
- `PUT /api/users/{id}/role` - Update user role

### Products
- `GET /api/products` - List all products
- `POST /api/products` - Create product
- `GET /api/products/{id}` - Get product
- `PUT /api/products/{id}` - Update product
- `DELETE /api/products/{id}` - Delete product

## User Roles

### Admin
- Full access to all features
- User management
- Can edit/delete any products

### User
- Create and manage own products
- View all products
- No access to user management

## Database Schema

### Users Table
- id
- name
- email
- password
- role (user|admin)
- timestamps

### Products Table
- id
- user_id (foreign key)
- name
- description
- price (decimal)
- stock (integer)
- timestamps

## Testing

### Backend Tests
```bash
cd backend
php artisan test
```

### Run Specific Test
```bash
php artisan test --filter AuthTest
```

## Development

### Backend Commands
```bash
# Create migration
php artisan make:migration create_example_table

# Create model with migration
php artisan make:model Example -m

# Create controller
php artisan make:controller ExampleController --api

# Create seeder
php artisan make:seeder ExampleSeeder
```

### Frontend Commands
```bash
# Run linter
npm run lint

# Build for production
npm run build

# Preview production build
npm run preview
```

## Environment Variables

### Backend (.env)
```
APP_NAME=VueLaravelTemplate
APP_KEY=base64:...
DB_CONNECTION=mysql
DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=laravel
DB_USERNAME=root
DB_PASSWORD=
SANCTUM_STATEFUL_DOMAINS=localhost:5173
```

### Frontend
API URL is configured in `vite.config.js` proxy settings.

## Production Deployment

1. Build frontend:
   ```bash
   cd frontend
   npm run build
   ```

2. Configure Laravel for production:
   ```bash
   php artisan config:cache
   php artisan route:cache
   php artisan view:cache
   ```

3. Set up proper database (MySQL/PostgreSQL)
4. Configure web server (nginx/Apache)
5. Set up SSL certificates
6. Update CORS and Sanctum configurations

## Security Notes

- Change default passwords immediately
- Generate new APP_KEY for production
- Configure SANCTUM_STATEFUL_DOMAINS properly
- Use HTTPS in production
- Keep dependencies updated
- Implement rate limiting
- Use environment variables for sensitive data

## License

MIT License - feel free to use this template for your projects.

## Screenshots

See the `/screenshots` folder for application screenshots.
