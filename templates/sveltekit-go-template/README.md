# SvelteKit + Go Template

A production-ready full-stack template with SvelteKit frontend, Go Fiber backend, PostgreSQL database, and session-based authentication.

## Features

- **Frontend**: SvelteKit + Tailwind CSS
- **Backend**: Go with Fiber framework
- **Database**: PostgreSQL with UUID primary keys
- **Authentication**: Session-based auth
- **Admin Dashboard**: Role-based access control
- **CRUD Operations**: Complete product management
- **Containerization**: Docker + Docker Compose
- **Testing**: Go tests included

## Project Structure

```
sveltekit-go-template/
├── backend/
│   ├── main.go             # Main application
│   ├── main_test.go        # Tests
│   ├── go.mod              # Go dependencies
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── lib/
│   │   │   ├── components/ # Svelte components
│   │   │   └── stores/     # Svelte stores
│   │   └── routes/         # SvelteKit routes
│   ├── package.json
│   └── Dockerfile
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
go mod download

# Copy environment file
cp .env.example .env

# Run the server
go run main.go

# Run tests
go test -v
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

## API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `POST /api/login` - Login (creates session)
- `POST /api/logout` - Logout (destroys session)
- `GET /api/me` - Get current user (requires auth)

### Products
- `GET /api/products` - List all products
- `POST /api/products` - Create product (requires auth)
- `PUT /api/products/:id` - Update product (requires auth)
- `DELETE /api/products/:id` - Delete product (requires auth)

### Admin (requires admin role)
- `GET /api/admin/users` - List all users

## User Roles

### Admin
- Full access to all features
- User management via admin dashboard
- Can manage any products

### User
- Create and manage own products
- View all products
- No access to admin features

## Database Schema

### Users Table
- id (UUID, primary key)
- email (unique)
- username (unique)
- password (bcrypt hashed)
- role (user|admin)
- created_at (timestamp)

### Products Table
- id (UUID, primary key)
- name
- description
- price (decimal)
- user_id (foreign key -> users.id)
- created_at (timestamp)
- updated_at (timestamp)

## Development

### Backend Commands
```bash
# Format code
go fmt ./...

# Run tests
go test -v

# Build binary
go build -o server main.go

# Run with hot reload (install air first)
air
```

### Frontend Commands
```bash
# Type checking
npm run check

# Watch mode for type checking
npm run check:watch

# Build for production
npm run build

# Preview production build
npm run preview
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgres://postgres:postgres@localhost:5432/sveltekit_go?sslmode=disable
PORT=8000
```

## Session Management

This template uses session-based authentication:
- Sessions are stored in memory (use Redis for production)
- Credentials are sent with each request
- CORS configured for localhost:5173

## Production Deployment

1. Build frontend:
   ```bash
   cd frontend
   npm run build
   ```

2. Build backend:
   ```bash
   cd backend
   go build -o server main.go
   ```

3. Set up PostgreSQL database
4. Configure environment variables
5. Set up reverse proxy (nginx/Caddy)
6. Enable SSL/TLS
7. Use proper session store (Redis recommended)

## Security Notes

- Session secret should be changed in production
- Use HTTPS in production
- Configure CORS for your domain
- Implement rate limiting
- Use secure session store (Redis, etc.)
- Keep dependencies updated
- Use environment variables for sensitive data

## Testing

### Backend Tests
```bash
cd backend
go test -v
```

### Run specific test
```bash
go test -v -run TestRegister
```

## Advanced Features

### Adding New Routes

**Backend (Go):**
```go
app.Get("/api/custom", func(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{"message": "Custom endpoint"})
})
```

**Frontend (SvelteKit):**
Create a new file in `src/routes/custom/+page.svelte`

### Database Migrations

This template uses raw SQL for simplicity. For production, consider:
- golang-migrate
- goose
- Atlas

## License

MIT License - feel free to use this template for your projects.

## Screenshots

See the `/screenshots` folder for application screenshots.
