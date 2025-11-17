# Development Guide

This guide covers development workflows, best practices, and advanced usage for the templates monorepo.

## Development Workflow

### 1. Setup Your Environment

```bash
# Clone and enter the project
git clone <repository-url>
cd TEMPLATES

# Choose a template
cd templates/react-fastapi-template

# Install dependencies
# See getting-started.md for specific instructions
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/my-new-feature
```

### 3. Make Changes

Edit code, add features, fix bugs...

### 4. Test Your Changes

```bash
# Run tests
npm test        # Frontend
pytest          # Python backend
go test         # Go backend
php artisan test # Laravel backend

# Or use the monorepo script
cd ../..
./build-all.sh
```

### 5. Commit and Push

```bash
git add .
git commit -m "Add new feature"
git push origin feature/my-new-feature
```

## Project Structure Best Practices

### Backend Structure

```
backend/
├── main.py / index.php / main.go
├── models/
├── controllers/
├── services/
├── utils/
├── tests/
├── .env.example
└── README.md
```

### Frontend Structure

```
frontend/
├── src/
│   ├── components/
│   ├── pages/ or views/
│   ├── stores/ or context/
│   ├── utils/
│   └── assets/
├── public/
├── tests/
└── package.json
```

## Code Style Guidelines

### JavaScript/TypeScript

Use ESLint and Prettier:

```json
// .eslintrc.json
{
  "extends": ["eslint:recommended"],
  "rules": {
    "semi": ["error", "always"],
    "quotes": ["error", "single"]
  }
}
```

### Python

Follow PEP 8:

```python
# Good
def calculate_total(items: list[dict]) -> float:
    """Calculate total price of items."""
    return sum(item['price'] for item in items)

# Bad
def calc(i):
    return sum(x['price'] for x in i)
```

### PHP

Follow PSR-12:

```php
// Good
class UserController
{
    public function index(): JsonResponse
    {
        return response()->json($users);
    }
}
```

### Go

Use gofmt and golint:

```go
// Good
func CalculateTotal(items []Item) float64 {
    total := 0.0
    for _, item := range items {
        total += item.Price
    }
    return total
}
```

## Testing Strategies

### Unit Tests

Test individual functions/methods:

```python
# Python
def test_calculate_total():
    items = [{'price': 10}, {'price': 20}]
    assert calculate_total(items) == 30
```

```javascript
// JavaScript
test('calculates total', () => {
  const items = [{price: 10}, {price: 20}];
  expect(calculateTotal(items)).toBe(30);
});
```

### Integration Tests

Test multiple components together:

```python
def test_create_user_endpoint(client):
    response = client.post('/users', json={
        'username': 'test',
        'email': 'test@example.com'
    })
    assert response.status_code == 201
```

### End-to-End Tests

Consider adding with:
- Playwright
- Cypress
- Selenium

## Database Migrations

### FastAPI (Alembic)

```bash
# Install Alembic
pip install alembic

# Initialize
alembic init migrations

# Create migration
alembic revision --autogenerate -m "Add users table"

# Apply migrations
alembic upgrade head
```

### Laravel

```bash
# Create migration
php artisan make:migration create_products_table

# Run migrations
php artisan migrate

# Rollback
php artisan migrate:rollback
```

### Go (Manual)

```go
// In main.go or separate migration file
func migrate() {
    db.Exec(`
        CREATE TABLE IF NOT EXISTS products (
            id UUID PRIMARY KEY,
            name VARCHAR(255),
            price DECIMAL(10,2)
        )
    `)
}
```

## API Development

### RESTful Conventions

```
GET    /api/items       # List items
POST   /api/items       # Create item
GET    /api/items/:id   # Get item
PUT    /api/items/:id   # Update item
DELETE /api/items/:id   # Delete item
```

### Versioning

```
GET /api/v1/items
GET /api/v2/items
```

### Response Format

```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "Item"
  },
  "meta": {
    "page": 1,
    "total": 100
  }
}
```

## State Management

### React (Context API)

```jsx
const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  return (
    <AuthContext.Provider value={{ user, setUser }}>
      {children}
    </AuthContext.Provider>
  );
}
```

### Vue (Pinia)

```javascript
export const useAuthStore = defineStore('auth', {
  state: () => ({ user: null }),
  actions: {
    async login(credentials) {
      // ...
    }
  }
});
```

### Svelte (Stores)

```javascript
import { writable } from 'svelte/store';

export const user = writable(null);
```

## Performance Optimization

### Frontend

1. **Code Splitting**
```javascript
// React
const Dashboard = lazy(() => import('./Dashboard'));

// Vue
const Dashboard = () => import('./Dashboard.vue');
```

2. **Memoization**
```javascript
// React
const memoizedValue = useMemo(() => expensive(data), [data]);
```

3. **Virtual Scrolling**
For large lists, use libraries like react-window or vue-virtual-scroller.

### Backend

1. **Database Indexes**
```sql
CREATE INDEX idx_user_email ON users(email);
```

2. **Query Optimization**
```python
# Use select_related / prefetch_related
users = User.objects.select_related('profile').all()
```

3. **Caching**
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def expensive_function(arg):
    # ...
```

## Security Best Practices

### Input Validation

```python
from pydantic import BaseModel, validator

class UserCreate(BaseModel):
    email: str
    password: str

    @validator('password')
    def password_strength(cls, v):
        if len(v) < 8:
            raise ValueError('Password too short')
        return v
```

### SQL Injection Prevention

```python
# Good - Parameterized query
cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))

# Bad - String interpolation
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
```

### XSS Prevention

```javascript
// React (automatic)
<div>{userInput}</div>

// Manual escaping
function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}
```

### CSRF Protection

```python
# FastAPI
from fastapi_csrf_protect import CsrfProtect

# Laravel (automatic)
@csrf

# Express.js
const csrf = require('csurf');
app.use(csrf());
```

## Logging and Monitoring

### Backend Logging

```python
# Python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info("User logged in", extra={"user_id": user.id})
```

```php
// Laravel
Log::info('User logged in', ['user_id' => $user->id]);
```

```go
// Go
log.Printf("User logged in: %d", userID)
```

### Frontend Logging

```javascript
// Error tracking
window.onerror = (msg, url, lineNo, columnNo, error) => {
  console.error('Error:', { msg, url, lineNo, error });
  // Send to error tracking service
};
```

## Debugging Tips

### Backend

```python
# Python debugger
import pdb; pdb.set_trace()

# Or use breakpoint() in Python 3.7+
breakpoint()
```

```javascript
// Node.js
node --inspect-brk app.js
# Then open chrome://inspect
```

### Frontend

```javascript
// React DevTools
// Vue DevTools
// Svelte DevTools

// Console debugging
console.log('Debug:', { data, state });
console.table(users);
```

### Docker Debugging

```bash
# View logs
docker-compose logs -f

# Enter container
docker-compose exec backend bash

# Check network
docker network inspect <network-name>
```

## Continuous Integration

### GitHub Actions Example

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-node@v2
      - run: npm install
      - run: npm test
```

## Documentation

### Code Comments

```python
def complex_function(data: dict) -> list:
    """
    Process complex data transformation.

    Args:
        data: Dictionary containing input data

    Returns:
        List of processed results

    Raises:
        ValueError: If data is invalid
    """
    # Implementation...
```

### API Documentation

- FastAPI: Automatic with `/docs`
- Laravel: Use L5 Swagger
- Custom: Use OpenAPI/Swagger

## Additional Resources

- [Clean Code Principles](https://github.com/ryanmcdermott/clean-code-javascript)
- [12 Factor App](https://12factor.net/)
- [API Design Guide](https://google.aip.dev/)

---

Happy developing! 💻
