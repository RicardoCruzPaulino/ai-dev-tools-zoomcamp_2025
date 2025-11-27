@echo off
REM Django TODO App - Windows Setup Script

echo.
echo ============================================
echo    Django TODO App - Automated Setup
echo ============================================
echo.

REM Check Python version
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    exit /b 1
)
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
pip install -r requirements.txt >nul 2>&1
echo Dependencies installed
echo.

REM Run migrations
echo Running migrations...
python manage.py migrate --noinput
echo Migrations completed
echo.

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput >nul 2>&1
echo Static files collected
echo.

REM Create superuser prompt
echo Setting up admin user...
echo You will now create a superuser account for the Django admin
set /p create_superuser="Create superuser now? (y/n): "
if /i "%create_superuser%"=="y" (
    python manage.py createsuperuser
) else (
    echo You can create a superuser later with: python manage.py createsuperuser
)
echo.

echo ============================================
echo    Setup Complete!
echo ============================================
echo.
echo Next steps:
echo 1. Activate virtual environment (if not already activated):
echo    venv\Scripts\activate
echo.
echo 2. Start the development server:
echo    python manage.py runserver
echo.
echo 3. Open in your browser:
echo    http://localhost:8000
echo.
echo 4. Admin panel:
echo    http://localhost:8000/admin
echo.
