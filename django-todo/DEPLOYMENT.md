# Django TODO App - Deployment Guide

This guide covers multiple deployment options for your Django TODO application.

## Table of Contents

1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [Heroku Deployment](#heroku-deployment)
3. [Docker & Docker Compose](#docker--docker-compose)
4. [AWS EC2 Deployment](#aws-ec2-deployment)
5. [PythonAnywhere](#pythonanywhere)
6. [DigitalOcean App Platform](#digitalocean-app-platform)

---

## Pre-Deployment Checklist

Before deploying, ensure you've completed the following:

- [ ] Set `DEBUG = False` in production settings
- [ ] Generate a secure `DJANGO_SECRET_KEY`:
  ```bash
  python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
  ```
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Run security checks: `python manage.py check --deploy`
- [ ] Set up a production database (PostgreSQL recommended)
- [ ] Configure email settings if needed
- [ ] Set up HTTPS/SSL certificate

---

## Heroku Deployment

### Prerequisites

- Heroku account (https://signup.heroku.com)
- Heroku CLI installed (https://devcenter.heroku.com/articles/heroku-cli)

### Step 1: Login to Heroku

```bash
heroku login
```

### Step 2: Create Heroku App

```bash
heroku create your-app-name
```

Replace `your-app-name` with your desired app name.

### Step 3: Add PostgreSQL Database

```bash
heroku addons:create heroku-postgresql:hobby-dev
```

### Step 4: Set Environment Variables

```bash
heroku config:set DEBUG=False
heroku config:set DJANGO_SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
```

### Step 5: Update Settings for Heroku

Add to your `todoproject/settings.py`:

```python
import dj_database_url

# Database - Use dj_database_url for Heroku
if config('DEBUG', default=True, cast=bool):
    # Development database
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
else:
    # Production database from DATABASE_URL
    DATABASES = {
        'default': dj_database_url.config(
            default='sqlite:///db.sqlite3',
            conn_max_age=600
        )
    }
```

### Step 6: Update requirements.txt

```bash
pip install dj-database-url
pip freeze > requirements.txt
```

### Step 7: Deploy

```bash
git add .
git commit -m "Prepare for Heroku deployment"
git push heroku main
```

### Step 8: Run Migrations on Heroku

```bash
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Step 9: View Logs

```bash
heroku logs --tail
```

### Step 10: Open Your App

```bash
heroku open
```

---

## Docker & Docker Compose

### Prerequisites

- Docker installed (https://www.docker.com/products/docker-desktop)
- Docker Compose (included with Docker Desktop)

### Option 1: Docker Only

#### Build Image

```bash
docker build -t django-todo:latest .
```

#### Run Container

```bash
docker run -p 8000:8000 \
  -e DEBUG=False \
  -e DJANGO_SECRET_KEY=your-secret-key \
  -e ALLOWED_HOSTS=localhost,127.0.0.1 \
  django-todo:latest
```

### Option 2: Docker Compose (Recommended)

#### Start Services

```bash
docker-compose up -d
```

This starts both PostgreSQL and the Django application.

#### Run Commands

```bash
# Create superuser
docker-compose exec web python manage.py createsuperuser

# Run migrations
docker-compose exec web python manage.py migrate

# View logs
docker-compose logs -f web
```

#### Stop Services

```bash
docker-compose down
```

#### Access Application

- Application: http://localhost:8000
- Admin: http://localhost:8000/admin

---

## AWS EC2 Deployment

### Prerequisites

- AWS account
- EC2 instance (Ubuntu 22.04 LTS t2.micro recommended)
- Security group allowing ports 80, 443, 22

### Step 1: Connect to Instance

```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

### Step 2: Update System

```bash
sudo apt update
sudo apt upgrade -y
```

### Step 3: Install Dependencies

```bash
sudo apt install -y python3.10 python3-pip python3-venv \
  nginx postgresql postgresql-contrib git curl
```

### Step 4: Clone Repository

```bash
cd /home/ubuntu
git clone https://github.com/yourusername/django-todo.git
cd django-todo
```

### Step 5: Setup Python Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Configure Environment

```bash
cp .env.example .env
nano .env  # Edit with your production settings
```

### Step 7: Setup PostgreSQL

```bash
sudo -u postgres psql << EOF
CREATE DATABASE todoapp;
CREATE USER todouser WITH PASSWORD 'strong-password';
ALTER ROLE todouser SET client_encoding TO 'utf8';
ALTER ROLE todouser SET default_transaction_isolation TO 'read committed';
ALTER ROLE todouser SET default_transaction_deferrable TO on;
ALTER ROLE todouser SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE todoapp TO todouser;
\q
EOF
```

### Step 8: Update Settings

Edit `.env`:
```env
DATABASE_URL=postgresql://todouser:strong-password@localhost:5432/todoapp
```

### Step 9: Run Migrations

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### Step 10: Create Systemd Service

```bash
sudo tee /etc/systemd/system/todoapp.service > /dev/null << EOF
[Unit]
Description=Django TODO Application
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/django-todo
Environment="PATH=/home/ubuntu/django-todo/venv/bin"
ExecStart=/home/ubuntu/django-todo/venv/bin/gunicorn \
  --workers 3 \
  --bind 127.0.0.1:8000 \
  todoproject.wsgi:application
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF
```

### Step 11: Enable and Start Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable todoapp
sudo systemctl start todoapp
sudo systemctl status todoapp
```

### Step 12: Configure Nginx

```bash
sudo tee /etc/nginx/sites-available/todoapp > /dev/null << EOF
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location /static/ {
        alias /home/ubuntu/django-todo/staticfiles/;
        expires 30d;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        client_max_body_size 10M;
    }
}
EOF
```

### Step 13: Enable Site and Test Nginx

```bash
sudo ln -s /etc/nginx/sites-available/todoapp /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 14: Setup SSL (Let's Encrypt)

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### Step 15: Test Your Deployment

Visit: https://your-domain.com

---

## PythonAnywhere

### Step 1: Create Account

Sign up at https://www.pythonanywhere.com

### Step 2: Upload Code

Using the Bash console:

```bash
git clone https://github.com/yourusername/django-todo.git
cd django-todo
```

### Step 3: Create Virtual Environment

```bash
mkvirtualenv --python=/usr/bin/python3.10 todoapp
pip install -r requirements.txt
```

### Step 4: Configure Web App

In the Web tab:
- Create new web app
- Choose "Manual configuration"
- Select Python 3.10
- Set WSGI configuration:

```python
# PythonAnywhere WSGI configuration
import os
import sys

path = '/home/yourusername/django-todo'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'todoproject.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### Step 5: Set Environment Variables

In the Web app settings, add to System environment variables:
```
DEBUG=False
DJANGO_SECRET_KEY=your-secret-key
ALLOWED_HOSTS=yourusername.pythonanywhere.com
```

### Step 6: Set Static Files

In Web app, Serving static files:
- URL: `/static/`
- Directory: `/home/yourusername/django-todo/staticfiles`

### Step 7: Run Migrations

In Bash console:

```bash
cd ~/django-todo
workon todoapp
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### Step 8: Reload Web App

In Web tab, click "Reload yourusername.pythonanywhere.com"

---

## DigitalOcean App Platform

### Step 1: Push Code to GitHub

Ensure your code is on GitHub.

### Step 2: Create App Platform App

1. Go to DigitalOcean dashboard
2. Click "Create" → "Apps"
3. Select your GitHub repository
4. Configure:
   - Branch: `main`
   - Source type: `Dockerfile`

### Step 3: Add Environment Variables

In the App Spec, add:

```yaml
envs:
  - key: DEBUG
    value: "False"
  - key: DJANGO_SECRET_KEY
    value: "your-secret-key"
  - key: ALLOWED_HOSTS
    value: "your-app.ondigitalocean.app"
```

### Step 4: Add Database

In Resources, add PostgreSQL database.

### Step 5: Update DATABASE_URL

Update `.env`:
```
DATABASE_URL=${DATABASE_URL}
```

### Step 6: Deploy

Click "Deploy" and wait for completion.

---

## Post-Deployment Checks

After deployment, verify:

```bash
# Check deployment
python manage.py check --deploy

# Verify static files are served
curl https://your-domain.com/static/css/style.css

# Check database connection
python manage.py dbshell

# View logs
# Platform-specific: check logs in your deployment provider
```

## Monitoring and Maintenance

### Enable Error Logging

In `todoproject/settings.py`:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/var/log/django/error.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

### Regular Backups

```bash
# PostgreSQL backup
pg_dump -U todouser todoapp > backup_$(date +%Y%m%d).sql

# Upload to cloud storage (S3, GCS, etc.)
aws s3 cp backup_*.sql s3://your-bucket/backups/
```

### Monitor Performance

- Use Django Debug Toolbar in development
- Monitor server resources (CPU, memory, disk)
- Set up error tracking (Sentry, Rollbar, etc.)
- Monitor uptime (UptimeRobot, etc.)

---

## Troubleshooting

### Static Files Not Loading

```bash
python manage.py collectstatic --clear --noinput
# Restart your application
```

### Database Connection Errors

```bash
# Check DATABASE_URL format
python manage.py dbshell
```

### Permission Denied Errors

```bash
# Ensure correct file permissions
chmod +x manage.py
sudo chown -R www-data:www-data /path/to/app
```

### 502 Bad Gateway

```bash
# Check application logs
# Restart application server
sudo systemctl restart todoapp

# Check Nginx configuration
sudo nginx -t
```

---

## Security Considerations

1. **HTTPS/SSL**: Always use HTTPS in production
2. **Secret Key**: Use a strong, unique secret key
3. **Database**: Use strong passwords, backup regularly
4. **Updates**: Keep dependencies updated
5. **CORS**: Configure CORS properly if needed
6. **CSRF**: Ensure CSRF protection is enabled
7. **Admin URL**: Change default admin URL path
8. **Dependencies**: Audit and update regularly

---

## Getting Help

- Django Documentation: https://docs.djangoproject.com
- Stack Overflow: Tag questions with `django`
- GitHub Issues: Report bugs in the project repo
- Django Forum: https://forum.djangoproject.com

Happy deploying! 🚀
