# Getting Started Guide

Welcome to the Production-Ready Templates Monorepo! This guide will help you get started with using and customizing these templates.

## Prerequisites

Before you begin, ensure you have the following installed:

### Required for All Templates
- **Git** - Version control
- **Docker & Docker Compose** - Containerization (highly recommended)
- **Text Editor/IDE** - VS Code, WebStorm, or your preferred editor

### Language-Specific Requirements

#### JavaScript/TypeScript Templates
- **Node.js 18+** and **npm** or **yarn**
- Required for: React+FastAPI, Vue+Laravel, SvelteKit+Go frontends

#### Python Templates
- **Python 3.11+** and **pip**
- Required for: React+FastAPI, Python AI Suite

#### PHP Template
- **PHP 8.3+**
- **Composer** (optional, not required for minimal stack)
- Required for: Vue+Laravel, PHP Minimal Stack

#### Go Template
- **Go 1.21+**
- Required for: SvelteKit+Go

#### Other Tools
- **FFmpeg** - For Python AI Suite video processing
- **Chrome/Chromium** - For Python AI Suite screenshots

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd TEMPLATES
```

### 2. Choose Your Template

Navigate to the template you want to use:

```bash
# Example: React + FastAPI
cd templates/react-fastapi-template

# Or: Vue + Laravel
cd templates/vue-laravel-template

# etc.
```

### 3. Review the README

Each template has its own comprehensive README:

```bash
cat README.md
```

### 4. Start with Docker (Easiest)

Most templates include Docker Compose configuration:

```bash
docker-compose up
```

This will:
- Build all containers
- Set up databases
- Start all services
- Run migrations/initialization

### 5. Access the Application

Default URLs (check template README for specifics):
- **Frontend**: http://localhost:5173 or http://localhost:3000
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (FastAPI templates)

## Manual Setup (Without Docker)

If you prefer not to use Docker, follow these steps:

### React + FastAPI Template

```bash
cd templates/react-fastapi-template

# Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

### Vue + Laravel Template

```bash
cd templates/vue-laravel-template

# Backend
cd backend
composer install
cp .env.example .env
php artisan key:generate
php artisan migrate
php artisan db:seed
php artisan serve

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

### SvelteKit + Go Template

```bash
cd templates/sveltekit-go-template

# Backend
cd backend
go mod download
cp .env.example .env
go run main.go

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

### PHP Minimal Stack

```bash
cd templates/php-minimal-stack
php -S localhost:8000 -t public
```

### Python AI Automation Suite

```bash
cd templates/python-ai-automation-suite
pip install -r requirements.txt
python cli.py --help
```

### HTML5 Game Pack

```bash
cd templates/html5-game-pack
python -m http.server 8000
# Or: npx serve
```

## Environment Variables

All templates use environment variables for configuration.

### Setup Steps

1. Copy the example file:
```bash
cp .env.example .env
```

2. Edit `.env` with your values:
```bash
# Example for React+FastAPI
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql://user:password@localhost/dbname
```

3. Never commit `.env` to version control!

### Generating Secrets

```bash
# Generate a secret key (Linux/Mac)
openssl rand -hex 32

# Or with Python
python -c "import secrets; print(secrets.token_hex(32))"
```

## Database Setup

### SQLite (PHP Minimal, React+FastAPI default)
- No setup required
- Database file created automatically
- Perfect for development

### PostgreSQL (SvelteKit+Go, recommended for production)
```bash
# With Docker
docker-compose up postgres

# Or install locally
# Ubuntu/Debian
sudo apt-get install postgresql

# macOS
brew install postgresql
```

### MySQL (Vue+Laravel)
```bash
# With Docker
docker-compose up mysql

# Or install locally
# Ubuntu/Debian
sudo apt-get install mysql-server

# macOS
brew install mysql
```

## Common Commands

### Run Tests

```bash
# All templates
./build-all.sh

# React+FastAPI
cd templates/react-fastapi-template/backend
pytest

# Vue+Laravel
cd templates/vue-laravel-template/backend
php artisan test

# SvelteKit+Go
cd templates/sveltekit-go-template/backend
go test -v

# PHP Minimal
cd templates/php-minimal-stack
php tests/DatabaseTest.php
```

### Build for Production

```bash
# Frontend builds
cd frontend
npm run build

# Backend (if applicable)
# FastAPI: No build needed
# Laravel: php artisan config:cache
# Go: go build -o server
```

## IDE Setup

### VS Code

Recommended extensions:
- **ESLint** - JavaScript linting
- **Prettier** - Code formatting
- **Volar** - Vue.js support
- **Svelte** - Svelte support
- **Python** - Python support
- **PHP Intelephense** - PHP support
- **Go** - Go support

### Settings

Create `.vscode/settings.json`:
```json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": true
  },
  "files.exclude": {
    "**/__pycache__": true,
    "**/node_modules": true,
    "**/.git": true
  }
}
```

## Troubleshooting

### Port Already in Use

```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
# Backend: change in docker-compose.yml or .env
# Frontend: vite.config.js or package.json
```

### Database Connection Errors

1. Check database is running:
```bash
docker-compose ps
```

2. Verify connection string in `.env`

3. Check firewall/network settings

### Permission Errors

```bash
# Fix file permissions
chmod +x build-all.sh
chmod -R 755 templates/

# Docker permission (Linux)
sudo usermod -aG docker $USER
```

### Module Not Found

```bash
# Reinstall dependencies
rm -rf node_modules package-lock.json
npm install

# Python
pip install -r requirements.txt --force-reinstall

# Go
go mod tidy
```

## Next Steps

1. **Explore the Template** - Browse the code and understand the structure
2. **Read the Docs** - Check out [Development Guide](development.md)
3. **Customize** - Modify to fit your needs
4. **Deploy** - See [Deployment Guide](deployment.md)

## Getting Help

- **Template Issues**: Check the template's README
- **General Questions**: Open an issue on GitHub
- **Security Issues**: Email security@example.com

## Useful Resources

- [Docker Documentation](https://docs.docker.com/)
- [Node.js Documentation](https://nodejs.org/docs/)
- [Python Documentation](https://docs.python.org/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Laravel Documentation](https://laravel.com/docs/)
- [SvelteKit Documentation](https://kit.svelte.dev/)
- [Go Documentation](https://go.dev/doc/)

---

Ready to build something awesome! 🚀
