#!/bin/bash

# Django TODO App - Setup Script

set -e  # Exit on error

echo "╔════════════════════════════════════════════╗"
echo "║   Django TODO App - Automated Setup        ║"
echo "╚════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "✓ Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 is not installed. Please install Python 3.10 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "  Found Python $PYTHON_VERSION"
echo ""

# Create virtual environment
echo "✓ Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "  Virtual environment created"
else
    echo "  Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "✓ Activating virtual environment..."
source venv/bin/activate
echo "  Virtual environment activated"
echo ""

# Install dependencies
echo "✓ Installing dependencies..."
pip install --upgrade pip setuptools wheel > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
echo "  Dependencies installed"
echo ""

# Run migrations
echo "✓ Running migrations..."
python manage.py migrate --noinput
echo "  Migrations completed"
echo ""

# Collect static files
echo "✓ Collecting static files..."
python manage.py collectstatic --noinput > /dev/null 2>&1
echo "  Static files collected"
echo ""

# Create superuser prompt
echo "✓ Setting up admin user..."
echo "  You will now create a superuser account for the Django admin"
echo "  (leave blank to skip)"
read -p "  Create superuser now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python manage.py createsuperuser
else
    echo "  You can create a superuser later with: python manage.py createsuperuser"
fi
echo ""

echo "╔════════════════════════════════════════════╗"
echo "║   Setup Complete! ✓                        ║"
echo "╚════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment (if not already activated):"
echo "   source venv/bin/activate"
echo ""
echo "2. Start the development server:"
echo "   python manage.py runserver"
echo ""
echo "3. Open in your browser:"
echo "   http://localhost:8000"
echo ""
echo "4. Admin panel:"
echo "   http://localhost:8000/admin"
echo ""
