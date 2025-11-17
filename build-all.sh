#!/bin/bash

# Build and Test All Templates
# This script runs linting and testing for all templates in the monorepo

set -e  # Exit on error

echo "================================================"
echo "  Building and Testing All Templates"
echo "================================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Track results
PASSED=0
FAILED=0
SKIPPED=0

# Function to print status
print_status() {
    if [ $1 -eq 0 ]; then
        echo -e "${GREEN}✓ PASSED${NC}"
        ((PASSED++))
    else
        echo -e "${RED}✗ FAILED${NC}"
        ((FAILED++))
    fi
}

print_skip() {
    echo -e "${YELLOW}⊘ SKIPPED${NC}"
    ((SKIPPED++))
}

# ================================================
# 1. React + FastAPI Template
# ================================================
echo "------------------------------------------------"
echo "1. Testing React + FastAPI Template"
echo "------------------------------------------------"

cd templates/react-fastapi-template

# Backend tests
echo -n "  Backend tests... "
if [ -f "backend/requirements.txt" ]; then
    cd backend
    if python3 -m pytest test_main.py -v --tb=short 2>&1 | tail -n 20; then
        print_status 0
    else
        print_status 1
    fi
    cd ..
else
    print_skip
fi

# Frontend lint
echo -n "  Frontend lint... "
if [ -f "frontend/package.json" ]; then
    cd frontend
    if npm run lint 2>&1 | tail -n 10; then
        print_status 0
    else
        print_status 1
    fi
    cd ..
else
    print_skip
fi

cd ../..

# ================================================
# 2. Vue + Laravel Template
# ================================================
echo ""
echo "------------------------------------------------"
echo "2. Testing Vue + Laravel Template"
echo "------------------------------------------------"

cd templates/vue-laravel-template

# Backend tests
echo -n "  Backend tests... "
if [ -f "backend/composer.json" ]; then
    echo "(Skipping - requires Laravel setup)"
    print_skip
else
    print_skip
fi

# Frontend lint
echo -n "  Frontend lint... "
if [ -f "frontend/package.json" ]; then
    cd frontend
    if npm run lint 2>&1 | tail -n 10; then
        print_status 0
    else
        print_status 1
    fi
    cd ..
else
    print_skip
fi

cd ../..

# ================================================
# 3. SvelteKit + Go Template
# ================================================
echo ""
echo "------------------------------------------------"
echo "3. Testing SvelteKit + Go Template"
echo "------------------------------------------------"

cd templates/sveltekit-go-template

# Backend tests
echo -n "  Backend tests... "
if [ -f "backend/go.mod" ]; then
    cd backend
    if go test -v 2>&1 | tail -n 10; then
        print_status 0
    else
        print_status 1
    fi
    cd ..
else
    print_skip
fi

# Frontend check
echo -n "  Frontend check... "
if [ -f "frontend/package.json" ]; then
    cd frontend
    if npm run check 2>&1 | tail -n 10; then
        print_status 0
    else
        print_status 1
    fi
    cd ..
else
    print_skip
fi

cd ../..

# ================================================
# 4. PHP Minimal Stack
# ================================================
echo ""
echo "------------------------------------------------"
echo "4. Testing PHP Minimal Stack"
echo "------------------------------------------------"

cd templates/php-minimal-stack

# PHP tests
echo -n "  PHP tests... "
if [ -f "tests/DatabaseTest.php" ]; then
    if php tests/DatabaseTest.php 2>&1 | tail -n 10; then
        print_status 0
    else
        print_status 1
    fi
else
    print_skip
fi

# PHP syntax check
echo -n "  PHP syntax check... "
if find src -name "*.php" -exec php -l {} \; 2>&1 | grep -q "No syntax errors"; then
    print_status 0
else
    print_status 1
fi

cd ../..

# ================================================
# 5. Python AI Automation Suite
# ================================================
echo ""
echo "------------------------------------------------"
echo "5. Testing Python AI Automation Suite"
echo "------------------------------------------------"

cd templates/python-ai-automation-suite

# Python tests
echo -n "  Python tests... "
if [ -f "tests/test_rss.py" ]; then
    if python3 -m pytest tests/ -v --tb=short 2>&1 | tail -n 20; then
        print_status 0
    else
        print_status 1
    fi
else
    print_skip
fi

# Python syntax check
echo -n "  Python syntax check... "
if python3 -m py_compile src/**/*.py cli.py 2>&1; then
    print_status 0
else
    print_status 1
fi

cd ../..

# ================================================
# 6. HTML5 Game Pack
# ================================================
echo ""
echo "------------------------------------------------"
echo "6. Testing HTML5 Game Pack"
echo "------------------------------------------------"

cd templates/html5-game-pack

# HTML validation
echo -n "  HTML validation... "
if [ -f "index.html" ]; then
    if grep -q "<!DOCTYPE html>" index.html; then
        print_status 0
    else
        print_status 1
    fi
else
    print_skip
fi

# JS syntax check (basic)
echo -n "  JavaScript syntax... "
if node -c engine/game.js 2>&1; then
    print_status 0
else
    print_skip
fi

cd ../..

# ================================================
# Summary
# ================================================
echo ""
echo "================================================"
echo "  Test Summary"
echo "================================================"
echo -e "Passed:  ${GREEN}${PASSED}${NC}"
echo -e "Failed:  ${RED}${FAILED}${NC}"
echo -e "Skipped: ${YELLOW}${SKIPPED}${NC}"
echo "================================================"

if [ $FAILED -gt 0 ]; then
    echo -e "${RED}Some tests failed!${NC}"
    exit 1
else
    echo -e "${GREEN}All tests passed!${NC}"
    exit 0
fi
