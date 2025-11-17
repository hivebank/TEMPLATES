# Production-Ready Project Templates Monorepo

A comprehensive collection of 6 production-ready, full-stack project templates covering modern web development stacks. Each template is complete with authentication, CRUD operations, testing, Docker support, and extensive documentation.

## 📦 Templates Overview

### 1. React + FastAPI Template
**Tech Stack:** React 18, FastAPI, SQLAlchemy, JWT, Tailwind CSS

A modern full-stack template with React frontend and Python FastAPI backend.

**Features:**
- JWT-based authentication with bcrypt password hashing
- Complete CRUD operations with Items model
- React Router for navigation
- Tailwind CSS for styling
- SQLite database (easily switchable to PostgreSQL/MySQL)
- Docker + Docker Compose setup
- GitHub Actions CI/CD pipeline
- Comprehensive unit tests (Pytest + Vitest)

**Quick Start:**
```bash
cd templates/react-fastapi-template
docker-compose up
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

[📖 Full Documentation](templates/react-fastapi-template/README.md)

---

### 2. Vue + Laravel Template
**Tech Stack:** Vue 3, Laravel 10, Pinia, Sanctum, MySQL, Tailwind CSS

Enterprise-grade full-stack template with Vue 3 and Laravel.

**Features:**
- Laravel Sanctum API token authentication
- Role-based access control (Admin/User)
- Pinia state management
- Product management with policies
- MySQL database with migrations and seeders
- User management dashboard (Admin only)
- PHPUnit tests
- Docker containerization

**Quick Start:**
```bash
cd templates/vue-laravel-template
docker-compose up
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
```

**Default Credentials:**
- Admin: admin@example.com / password
- User: user@example.com / password

[📖 Full Documentation](templates/vue-laravel-template/README.md)

---

### 3. SvelteKit + Go Template
**Tech Stack:** SvelteKit, Go Fiber, PostgreSQL, Svelte Stores

Modern full-stack with SvelteKit frontend and Go backend.

**Features:**
- Session-based authentication with cookies
- Go Fiber web framework
- PostgreSQL with UUID primary keys
- Svelte stores for state management
- Admin dashboard with user management
- Product CRUD operations
- Go unit tests
- Responsive Tailwind CSS design

**Quick Start:**
```bash
cd templates/sveltekit-go-template
docker-compose up
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
```

[📖 Full Documentation](templates/sveltekit-go-template/README.md)

---

### 4. PHP Minimal Stack
**Tech Stack:** Pure PHP 8.3, SQLite, No frameworks

Ultra-minimal MVC framework built from scratch with zero dependencies.

**Features:**
- Pure PHP 8.3 - no Composer dependencies
- Minimal MVC architecture (Router, Controllers, Models, Views)
- SQLite file-based database
- User authentication (login/register)
- File upload system with validation
- Session management
- Inline CSS - no build process
- Perfect for learning or small projects

**Quick Start:**
```bash
cd templates/php-minimal-stack
php -S localhost:8000 -t public
# Visit: http://localhost:8000
```

[📖 Full Documentation](templates/php-minimal-stack/README.md)

---

### 5. Python AI Automation Suite
**Tech Stack:** Python 3.11, FFmpeg, BeautifulSoup, Feedparser

Comprehensive automation toolkit for common AI/automation tasks.

**Features:**
- **RSS Ingestion:** Fetch and parse RSS feeds
- **Video Concatenation:** Merge videos with FFmpeg
- **Text-to-Speech:** Convert text to speech (extensible)
- **Screenshot Automation:** Capture website screenshots
- **PDF Summarization:** Extract and summarize PDF content
- CLI interface for all tools
- Modular, extensible architecture
- Batch processing support
- Docker containerization

**Quick Start:**
```bash
cd templates/python-ai-automation-suite
pip install -r requirements.txt

# Fetch RSS feed
python cli.py rss --url https://hnrss.org/frontpage --output feeds.json

# Concatenate videos
python cli.py video --input video1.mp4 video2.mp4 --output merged.mp4

# Generate speech
python cli.py tts --text "Hello world" --output speech.mp3
```

[📖 Full Documentation](templates/python-ai-automation-suite/README.md)

---

### 6. HTML5 Game Pack
**Tech Stack:** HTML5 Canvas, Vanilla JavaScript, PWA

Collection of 5 classic arcade games with PWA support.

**Games Included:**
- 🐍 **Snake:** Classic grid-based snake game
- 🐦 **Flappy Bird:** Tap-to-flap arcade action
- 🎴 **Memory Match:** Card matching memory game
- 🧱 **Breakout:** Paddle and brick breaking
- 👾 **Space Invaders:** Defend against alien invasion

**Features:**
- Progressive Web App (installable)
- Offline play with service worker
- Local high score persistence
- Web Audio API sound effects
- Mobile-responsive touch controls
- Shared game engine
- No external dependencies

**Quick Start:**
```bash
cd templates/html5-game-pack
python -m http.server 8000
# Visit: http://localhost:8000
```

[📖 Full Documentation](templates/html5-game-pack/README.md)

---

## 🚀 Getting Started

### Prerequisites

- **Docker & Docker Compose** (recommended for all templates)
- **Node.js 18+** (for JavaScript/TypeScript templates)
- **Python 3.11+** (for Python templates)
- **PHP 8.3+** (for PHP template)
- **Go 1.21+** (for Go template)

### Quick Setup

1. Clone this repository:
```bash
git clone <repository-url>
cd TEMPLATES
```

2. Choose a template and navigate to it:
```bash
cd templates/react-fastapi-template
```

3. Follow the template's README for specific setup instructions.

### Using Docker (Recommended)

Most templates include Docker support:
```bash
docker-compose up
```

## 📋 Template Comparison

| Template | Frontend | Backend | Database | Auth Method | Best For |
|----------|----------|---------|----------|-------------|----------|
| React + FastAPI | React 18 | FastAPI | SQLite/PostgreSQL | JWT | Modern Python API |
| Vue + Laravel | Vue 3 | Laravel 10 | MySQL | Sanctum | Enterprise PHP |
| SvelteKit + Go | SvelteKit | Go Fiber | PostgreSQL | Sessions | High-performance |
| PHP Minimal | Pure PHP | Pure PHP | SQLite | Sessions | Learning/Small apps |
| Python AI Suite | CLI | Python | - | - | Automation tasks |
| HTML5 Games | Vanilla JS | - | LocalStorage | - | Game development |

## 🛠️ Common Features

All templates include:

✅ **Authentication:** User registration and login
✅ **Database:** Configured with migrations/schema
✅ **CRUD Operations:** Complete examples
✅ **Testing:** Unit and/or integration tests
✅ **Docker:** Containerization support
✅ **Documentation:** Comprehensive README files
✅ **Production-Ready:** Security best practices
✅ **Environment Variables:** Secure configuration

## 📚 Documentation

- [Getting Started Guide](docs/getting-started.md)
- [Development Guide](docs/development.md)
- [Deployment Guide](docs/deployment.md)
- [Contribution Guidelines](docs/contributing.md)

## 🧪 Testing

Run tests for all templates:
```bash
./build-all.sh
```

Or test individual templates:
```bash
cd templates/react-fastapi-template/backend
pytest

cd templates/vue-laravel-template/backend
php artisan test

cd templates/sveltekit-go-template/backend
go test -v
```

## 🏗️ Project Structure

```
TEMPLATES/
├── templates/
│   ├── react-fastapi-template/
│   ├── vue-laravel-template/
│   ├── sveltekit-go-template/
│   ├── php-minimal-stack/
│   ├── python-ai-automation-suite/
│   └── html5-game-pack/
├── docs/
│   ├── getting-started.md
│   ├── development.md
│   ├── deployment.md
│   └── contributing.md
├── build-all.sh
└── README.md
```

## 💡 Use Cases

### For Learning
- **PHP Minimal Stack:** Understand MVC architecture from scratch
- **HTML5 Game Pack:** Learn game development basics
- **React + FastAPI:** Modern full-stack development

### For Production
- **Vue + Laravel:** Enterprise applications
- **SvelteKit + Go:** High-performance apps
- **React + FastAPI:** SaaS applications

### For Automation
- **Python AI Suite:** Content processing, automation pipelines

## 🔒 Security Notes

All templates follow security best practices:
- Password hashing (bcrypt)
- SQL injection prevention (prepared statements/ORMs)
- XSS protection (output escaping)
- CSRF protection (where applicable)
- Environment variable configuration
- Secure session management

**Important:** Change default secrets and keys in production!

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guidelines](docs/contributing.md).

Ways to contribute:
- Add new templates
- Improve existing templates
- Fix bugs
- Enhance documentation
- Add tests

## 📄 License

MIT License - feel free to use these templates in your projects!

Each template is independently usable and comes with its own MIT license.

## 🆘 Support

- **Issues:** Open an issue in this repository
- **Documentation:** Check individual template READMEs
- **Examples:** Each template includes working examples

## 🎯 Roadmap

Future templates to consider:
- [ ] Next.js + NestJS (TypeScript full-stack)
- [ ] Flutter + Firebase (Mobile)
- [ ] React Native + GraphQL
- [ ] Django + htmx
- [ ] Rust + Actix-web
- [ ] Astro + Supabase

## ⭐ Star History

If you find these templates useful, please consider starring this repository!

## 👥 Contributors

Built with ❤️ by the developer community.

## 📞 Contact

For questions or suggestions, please open an issue.

---

**Happy Coding! 🚀**
