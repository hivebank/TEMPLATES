# PHP Minimal Stack

An ultra-minimal MVC framework built with pure PHP 8.3, featuring SQLite storage, authentication, and file uploads - all without external dependencies.

## Features

- **Pure PHP 8.3** - No frameworks, no Composer dependencies
- **Minimal MVC Architecture** - Simple and easy to understand
- **SQLite Database** - File-based database, no setup required
- **User Authentication** - Login and registration system
- **File Upload System** - With validation and size limits
- **Clean Routing** - Simple router with GET/POST support
- **Session Management** - Built-in PHP sessions
- **Inline CSS** - No external stylesheets needed

## Project Structure

```
php-minimal-stack/
├── public/
│   ├── index.php          # Entry point
│   └── .htaccess          # Apache rewrite rules
├── src/
│   ├── Database.php       # Database connection & setup
│   ├── Router.php         # Simple routing system
│   ├── controllers/       # Controller classes
│   │   ├── AuthController.php
│   │   ├── HomeController.php
│   │   └── FileController.php
│   ├── models/            # Model classes
│   │   ├── User.php
│   │   └── File.php
│   └── views/             # View templates
│       ├── layout.php
│       ├── home.php
│       ├── login.php
│       ├── register.php
│       ├── dashboard.php
│       ├── upload.php
│       └── files.php
├── uploads/               # File upload directory
├── tests/                 # Simple tests
├── database.sqlite        # SQLite database (auto-created)
└── Dockerfile
```

## Quick Start

### Using PHP Built-in Server

```bash
# Navigate to project directory
cd php-minimal-stack

# Start PHP built-in server
php -S localhost:8000 -t public

# Visit http://localhost:8000
```

### Using Docker

```bash
# Build image
docker build -t php-minimal-stack .

# Run container
docker run -p 8080:80 php-minimal-stack

# Visit http://localhost:8080
```

### Using Apache

1. Configure Apache to point to the `public` directory
2. Ensure `mod_rewrite` is enabled
3. Visit your configured domain

## Routes

- `GET /` - Home page
- `GET /login` - Login page
- `POST /login` - Process login
- `GET /register` - Registration page
- `POST /register` - Process registration
- `GET /logout` - Logout
- `GET /dashboard` - User dashboard (requires auth)
- `GET /upload` - File upload page (requires auth)
- `POST /upload` - Process file upload (requires auth)
- `GET /files` - List user's files (requires auth)
- `GET /delete-file?id={id}` - Delete file (requires auth)

## Database Schema

### Users Table
- id (INTEGER, primary key, autoincrement)
- username (TEXT, unique, not null)
- email (TEXT, unique, not null)
- password (TEXT, not null, bcrypt hashed)
- created_at (DATETIME, default current timestamp)

### Files Table
- id (INTEGER, primary key, autoincrement)
- user_id (INTEGER, foreign key -> users.id)
- filename (TEXT, not null) - stored filename
- original_name (TEXT, not null) - original filename
- file_size (INTEGER, not null) - size in bytes
- mime_type (TEXT, not null)
- uploaded_at (DATETIME, default current timestamp)

## File Upload Configuration

**Allowed File Types:**
- Images: JPEG, PNG, GIF
- Documents: PDF, TXT

**Maximum File Size:** 5MB

**Upload Directory:** `/uploads`

Files are renamed with unique IDs to prevent conflicts.

## Security Features

- **Password Hashing**: Using PHP's `password_hash()` with bcrypt
- **Session Management**: Built-in PHP sessions
- **SQL Injection Protection**: Using PDO prepared statements
- **XSS Protection**: Output escaping with `htmlspecialchars()`
- **File Upload Validation**: Type and size checking
- **Authentication Guards**: Routes protected with session checks

## Adding New Features

### Add a New Route

1. Define route in `public/index.php`:
   ```php
   $router->get('/new-page', 'NewController@index');
   ```

2. Create controller in `src/controllers/NewController.php`:
   ```php
   <?php
   class NewController {
       public function index() {
           require BASE_PATH . '/src/views/new-page.php';
       }
   }
   ```

3. Create view in `src/views/new-page.php`:
   ```php
   <?php
   $title = 'New Page';
   ob_start();
   ?>
   <h1>New Page</h1>
   <?php
   $content = ob_get_clean();
   require 'layout.php';
   ?>
   ```

### Add a New Model

Create a new file in `src/models/`:
```php
<?php
class Example {
    public static function create($data) {
        $db = Database::getInstance()->getConnection();
        // Your code here
    }
}
```

## Testing

```bash
# Run database tests
php tests/DatabaseTest.php
```

## Deployment

### Production Checklist

1. **Security**:
   - Change session configuration
   - Set proper file permissions (644 for files, 755 for directories)
   - Enable HTTPS
   - Disable error display

2. **Performance**:
   - Enable OPcache
   - Use proper Apache/Nginx configuration
   - Optimize database queries

3. **Configuration**:
   ```php
   // In production
   ini_set('display_errors', '0');
   error_reporting(0);
   ```

## Requirements

- PHP 8.3 or higher
- SQLite3 extension
- Apache with mod_rewrite (or nginx with proper configuration)
- PDO SQLite extension

## Limitations

This is an intentionally minimal framework for learning and small projects:
- No ORM or query builder
- No template engine
- No dependency injection
- No middleware beyond basic auth checks
- In-memory session storage only

For production applications with complex requirements, consider using established frameworks like Laravel, Symfony, or Slim.

## License

MIT License - feel free to use this template for your projects.

## Screenshots

See the `/screenshots` folder for application screenshots.
