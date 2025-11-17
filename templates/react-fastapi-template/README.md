# React + FastAPI Template

A production-ready full-stack template with React frontend, FastAPI backend, JWT authentication, and Docker support.

## Features

- **Frontend**: React 18 + Vite + Tailwind CSS
- **Backend**: FastAPI with SQLAlchemy
- **Authentication**: JWT-based auth with bcrypt password hashing
- **CRUD Operations**: Complete example with Items model
- **Database**: SQLite (easily switchable to PostgreSQL/MySQL)
- **Containerization**: Docker + Docker Compose
- **CI/CD**: GitHub Actions workflow
- **Testing**: Pytest for backend, Vitest for frontend

## Project Structure

```
react-fastapi-template/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── test_main.py         # Backend tests
│   ├── requirements.txt     # Python dependencies
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── context/         # Auth context
│   │   ├── pages/           # Page components
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
└── .github/workflows/ci.yml
```

## Quick Start

### Using Docker Compose (Recommended)

```bash
# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Start all services
docker-compose up

# Access the application
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Manual Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
cp .env.example .env

# Run the server
uvicorn main:app --reload

# Run tests
pytest test_main.py -v
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env

# Run development server
npm run dev

# Run linter
npm run lint

# Build for production
npm run build
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info (requires auth)

### Items (CRUD)
- `POST /items` - Create new item
- `GET /items` - List all user's items
- `GET /items/{id}` - Get specific item
- `PUT /items/{id}` - Update item
- `DELETE /items/{id}` - Delete item

## Environment Variables

### Backend (.env)
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///./app.db
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

## Testing

### Backend Tests
```bash
cd backend
pytest test_main.py -v
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## Production Deployment

1. Update environment variables with production values
2. Use a production database (PostgreSQL recommended)
3. Generate a secure SECRET_KEY:
   ```bash
   openssl rand -hex 32
   ```
4. Build frontend for production:
   ```bash
   cd frontend
   npm run build
   ```
5. Configure reverse proxy (nginx/Apache)
6. Set up SSL certificates (Let's Encrypt)

## Database Migration

To switch from SQLite to PostgreSQL:

1. Install psycopg2:
   ```bash
   pip install psycopg2-binary
   ```

2. Update DATABASE_URL in .env:
   ```
   DATABASE_URL=postgresql://user:password@localhost/dbname
   ```

## Security Notes

- Always change SECRET_KEY in production
- Use HTTPS in production
- Configure CORS properly for your domain
- Keep dependencies updated
- Use environment variables for sensitive data

## License

MIT License - feel free to use this template for your projects.

## Screenshots

See the `/screenshots` folder for application screenshots.
