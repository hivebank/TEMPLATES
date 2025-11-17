# Contributing Guidelines

Thank you for considering contributing to the Production-Ready Templates Monorepo! This document outlines the process and guidelines for contributing.

## Ways to Contribute

- 🐛 Report bugs
- 💡 Suggest new features or templates
- 📝 Improve documentation
- 🔧 Fix bugs or implement features
- ✨ Add new templates
- 🧪 Add or improve tests

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch
4. Make your changes
5. Test your changes
6. Submit a pull request

## Development Setup

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/TEMPLATES.git
cd TEMPLATES

# Create a branch
git checkout -b feature/my-contribution

# Make changes...

# Test
./build-all.sh

# Commit
git add .
git commit -m "Description of changes"

# Push
git push origin feature/my-contribution
```

## Coding Standards

### General Principles

- **DRY**: Don't Repeat Yourself
- **KISS**: Keep It Simple, Stupid
- **SOLID**: Follow SOLID principles
- **Readable**: Write code for humans first

### Language-Specific

#### JavaScript/TypeScript
- Use ESLint and Prettier
- Prefer `const` over `let`
- Use async/await over callbacks
- Add JSDoc comments for complex functions

```javascript
/**
 * Calculate the total price of items
 * @param {Array<{price: number}>} items - Array of items
 * @returns {number} Total price
 */
function calculateTotal(items) {
  return items.reduce((sum, item) => sum + item.price, 0);
}
```

#### Python
- Follow PEP 8
- Use type hints
- Write docstrings for all functions
- Use meaningful variable names

```python
def calculate_total(items: list[dict]) -> float:
    """
    Calculate the total price of items.

    Args:
        items: List of item dictionaries with 'price' key

    Returns:
        Total price as a float
    """
    return sum(item['price'] for item in items)
```

#### PHP
- Follow PSR-12
- Use type declarations
- Add PHPDoc comments
- Use dependency injection

```php
/**
 * Calculate the total price of items
 *
 * @param array<array{price: float}> $items
 * @return float
 */
public function calculateTotal(array $items): float
{
    return array_sum(array_column($items, 'price'));
}
```

#### Go
- Run `gofmt` before committing
- Use meaningful names
- Add comments for exported functions
- Handle errors explicitly

```go
// CalculateTotal calculates the total price of items
func CalculateTotal(items []Item) float64 {
    total := 0.0
    for _, item := range items {
        total += item.Price
    }
    return total
}
```

## Testing Requirements

All contributions must include tests:

### Unit Tests
```python
# Python
def test_calculate_total():
    items = [{'price': 10}, {'price': 20}]
    assert calculate_total(items) == 30
```

```javascript
// JavaScript
test('calculates total correctly', () => {
  const items = [{price: 10}, {price: 20}];
  expect(calculateTotal(items)).toBe(30);
});
```

### Integration Tests
Test the full flow where applicable.

### Test Coverage
Aim for >80% code coverage.

## Documentation

### Code Comments
- Explain **why**, not **what**
- Update comments when changing code
- Remove commented-out code

### README Updates
If adding features, update:
- Template README
- Root README
- Relevant docs

### Example Usage
Include examples for new features:

```javascript
// Example: Using the new feature
const result = myNewFeature(input);
console.log(result);
```

## Adding a New Template

To add a completely new template:

1. Create directory:
```bash
mkdir -p templates/my-new-template
```

2. Include these files:
- `README.md` - Comprehensive documentation
- `docker-compose.yml` - Docker setup
- `.env.example` - Environment variables
- `Dockerfile` - If applicable
- Tests
- Example code

3. Follow existing template structure

4. Update root README

5. Add to `build-all.sh`

## Commit Messages

Use conventional commits format:

```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance

Examples:
```
feat(auth): add password reset functionality

fix(api): handle null values in user endpoint

docs(readme): update installation instructions

test(users): add tests for user creation
```

## Pull Request Process

1. **Create PR** with clear title and description
2. **Link Issues** if applicable
3. **Pass CI/CD** checks
4. **Request Review** from maintainers
5. **Address Feedback** promptly
6. **Squash Commits** if requested
7. **Merge** when approved

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] Added new tests
- [ ] Updated documentation

## Screenshots (if applicable)
Add screenshots here

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed code
- [ ] Commented complex code
- [ ] Updated documentation
- [ ] No new warnings
- [ ] Added tests
- [ ] All tests pass
```

## Code Review Guidelines

### For Reviewers
- Be respectful and constructive
- Ask questions instead of demanding changes
- Suggest alternatives
- Approve when satisfied

### For Authors
- Respond to all comments
- Don't take feedback personally
- Ask for clarification if needed
- Update code based on feedback

## Security

### Reporting Security Issues
**DO NOT** open public issues for security vulnerabilities.

Email: security@example.com

Include:
- Description of vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Security Best Practices
- No hardcoded secrets
- Validate all inputs
- Use parameterized queries
- Keep dependencies updated
- Follow OWASP guidelines

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

- Open a discussion on GitHub
- Ask in pull request comments
- Contact maintainers

## Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Mentioned in release notes
- Acknowledged in documentation

## Thank You!

Your contributions make this project better for everyone! 🙏

---

Happy Contributing! 🚀
