# Django TODO Application

A full-featured TODO application built with Django, featuring task creation, editing, deletion, due date assignment, and task completion tracking.

## 🎯 Key Takeaways for Developers

### What You'll Learn
This project demonstrates **production-ready Django development** with best practices for:
- **Full-Stack Web Development** - Backend (Django) + Frontend (Bootstrap)
- **Database Design** - Models, migrations, and ORM usage
- **Form Handling** - Validation, security, and user input processing
- **Class-Based Views** - Scalable and maintainable view architecture
- **Responsive Design** - Mobile-first Bootstrap 5 implementation
- **Deployment** - Docker, Heroku, AWS, and other platforms
- **Project Structure** - Professional Django project organization

### Quick Facts
- **Build Time**: ~2 hours from scratch
- **Code Lines**: 647+ lines of clean, documented code
- **Complexity**: Beginner to Intermediate
- **Real-World Ready**: Production configurations included
- **Deployment Options**: 5 different platforms supported

### Perfect For
- **Learning Django** - Complete working example with explanations
- **Portfolio Projects** - Show potential employers your Django skills
- **Rapid Prototyping** - Start with a solid foundation
- **Team Collaboration** - Well-documented and organized
- **Production Use** - Security, deployment, and scalability considered

---

## Features

- ✅ **Create Tasks** - Add new tasks with title, description, and due dates
- ✅ **Edit Tasks** - Modify existing tasks
- ✅ **Delete Tasks** - Remove tasks with confirmation
- ✅ **Mark as Completed** - Track task completion status
- ✅ **Due Dates** - Set and track task deadlines
- ✅ **Task Filtering** - Filter tasks by status (All, Pending, Completed)
- ✅ **Responsive Design** - Works on desktop and mobile devices
- ✅ **Admin Interface** - Manage tasks through Django admin

## Prerequisites

- Python 3.10+
- pip or uv package manager

## Getting Started (30 Seconds)

Want to see it in action immediately? Run these 3 commands:

```bash
git clone <repository-url> && cd django-todo
python -m venv venv && source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt && python manage.py migrate && python manage.py createsuperuser
python manage.py runserver  # Visit http://localhost:8000
```

**Done!** You now have a fully functional TODO application running locally.

---

## Quick Start (Detailed)

For a step-by-step walkthrough with explanations, follow these sections:

### 1. Clone the Repository

```bash
git clone <repository-url>
cd django-todo
```

### 2. Create Virtual Environment

```bash
# Using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# OR using uv
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# OR using uv
uv sync
```

### 4. Create Environment File

```bash
cp .env.example .env
```

Edit `.env` and set your configuration:
```
DEBUG=True
DJANGO_SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

### 8. Access the Application

- **Main App**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

---

## 📚 Project Structure & Code Organization

Learn Django's best practices through this organized codebase:

```
django-todo/
├── todoproject/                    # Main Django project
│   ├── settings.py                 # 📖 Learn: Django configuration
│   ├── urls.py                     # 📖 Learn: URL routing patterns
│   └── wsgi.py                     # 📖 Learn: WSGI application
│
├── todos/                          # Django app
│   ├── models.py                   # 📖 Learn: Database models
│   ├── views.py                    # 📖 Learn: Class-based views (6 CRUD views)
│   ├── forms.py                    # 📖 Learn: Django forms & validation
│   ├── urls.py                     # 📖 Learn: App-level URL routing
│   ├── admin.py                    # 📖 Learn: Django admin customization
│   └── migrations/                 # 📖 Learn: Database version control
│
├── templates/                      # HTML templates
│   ├── base.html                   # 📖 Learn: Template inheritance
│   └── todos/
│       ├── task_list.html          # 📖 Learn: Template loops & filters
│       ├── task_form.html          # 📖 Learn: Form rendering
│       ├── task_detail.html        # 📖 Learn: Template conditionals
│       └── task_confirm_delete.html
│
├── requirements.txt                # Dependencies (5 packages)
├── Dockerfile                      # 📖 Learn: Docker containerization
├── docker-compose.yml              # 📖 Learn: Multi-container setup
└── .env.example                    # 📖 Learn: Environment configuration
```

Each file includes comments explaining Django concepts. Perfect for learning!

---

## 🎓 Learning Path for Beginners

### Week 1: Fundamentals
1. **Day 1-2**: Read `models.py` - Understand database design
2. **Day 3-4**: Read `views.py` - Learn class-based views
3. **Day 5-6**: Explore `templates/` - Understand template rendering
4. **Day 7**: Try modifying small features

### Week 2: Intermediate Concepts
1. **Day 8-9**: Study `forms.py` - Learn form validation
2. **Day 10-11**: Explore `admin.py` - Customize admin interface
3. **Day 12-13**: Study deployment files (Dockerfile, Procfile)
4. **Day 14**: Deploy to a test platform

### Week 3: Advanced Topics
1. **Day 15-16**: Implement new features
2. **Day 17-18**: Optimize database queries
3. **Day 19-20**: Add unit tests
4. **Day 21**: Deploy to production

---

## Usage

### Creating a Task

1. Click "New Task" button or go to `/task/create/`
2. Fill in the task details:
   - **Title** (required)
   - **Description** (optional)
   - **Due Date** (optional)
3. Click "Create Task"

### Viewing Tasks

- **Task List**: View all tasks on the home page
- **Filter Tasks**: Use the filter buttons (All, Pending, Completed)
- **Task Details**: Click "View" to see full task details

### Editing a Task

1. Click "Edit" on a task
2. Modify the details
3. Click "Edit Task" to save

### Completing a Task

- **From Task List**: Check the checkbox next to a task
- **From Task Detail**: Click "Mark as Completed"

### Deleting a Task

1. Click "Delete" on a task
2. Confirm deletion on the confirmation page

## Project Structure

```
django-todo/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── pyproject.toml           # Project configuration (uv)
├── .env.example             # Example environment variables
├── .gitignore               # Git ignore file
├── README.md                # This file
│
├── todoproject/             # Main Django project
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # WSGI application
│
├── todos/                   # Django app
│   ├── migrations/          # Database migrations
│   ├── models.py            # Task model definition
│   ├── views.py             # View logic
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URL routing
│   ├── admin.py             # Admin configuration
│   └── apps.py              # App configuration
│
└── templates/               # HTML templates
    ├── base.html            # Base template
    └── todos/
        ├── task_list.html       # Task list view
        ├── task_form.html       # Create/Edit form
        ├── task_detail.html     # Task details
        └── task_confirm_delete.html  # Delete confirmation
```

## Deployment

### Preparing for Production

1. **Generate a Secure Secret Key**

```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

2. **Update Settings for Production**

Create `.env` file with production settings:

```env
DEBUG=False
DJANGO_SECRET_KEY=your-generated-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/todoapp
```

### Deploy to Heroku

1. **Install Heroku CLI**

```bash
# Download from https://devcenter.heroku.com/articles/heroku-cli
```

2. **Create Procfile**

```bash
echo "web: gunicorn todoproject.wsgi" > Procfile
```

3. **Add Production Dependencies**

```bash
pip install gunicorn whitenoise psycopg2-binary
pip freeze > requirements.txt
```

4. **Create Heroku App**

```bash
heroku login
heroku create your-app-name
```

5. **Set Environment Variables**

```bash
heroku config:set DEBUG=False
heroku config:set DJANGO_SECRET_KEY=your-secret-key
heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
```

6. **Deploy**

```bash
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Deploy to PythonAnywhere

1. **Sign up** at https://www.pythonanywhere.com

2. **Upload your code** via Git:

```bash
git clone https://github.com/yourname/django-todo.git
```

3. **Create Virtual Environment**

```bash
mkvirtualenv --python=/usr/bin/python3.10 mysite
pip install -r requirements.txt
```

4. **Configure Web App**

- In PythonAnywhere Web tab, create new web app
- Set Python version to 3.10
- Set WSGI configuration file path
- Update settings.py with your domain

5. **Set Static Files**

```
URL: /static/
Directory: /home/username/django-todo/staticfiles
```

6. **Reload Web App**

### Deploy to AWS (EC2)

1. **Launch EC2 Instance**

```bash
# Use Ubuntu 22.04 LTS
```

2. **Install Dependencies**

```bash
sudo apt update
sudo apt install python3.10 python3-pip python3-venv nginx
```

3. **Clone Repository**

```bash
git clone https://github.com/yourname/django-todo.git
cd django-todo
```

4. **Create Virtual Environment**

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

5. **Collect Static Files**

```bash
python manage.py collectstatic --noinput
```

6. **Create Systemd Service File**

```bash
sudo nano /etc/systemd/system/todoapp.service
```

```ini
[Unit]
Description=Django TODO Application
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/django-todo
ExecStart=/home/ubuntu/django-todo/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:8000 todoproject.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

7. **Enable and Start Service**

```bash
sudo systemctl daemon-reload
sudo systemctl enable todoapp
sudo systemctl start todoapp
```

8. **Configure Nginx**

```bash
sudo nano /etc/nginx/sites-available/todoapp
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location /static/ {
        alias /home/ubuntu/django-todo/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

9. **Enable Site and Restart Nginx**

```bash
sudo ln -s /etc/nginx/sites-available/todoapp /etc/nginx/sites-enabled/
sudo systemctl restart nginx
```

## Troubleshooting

### Migration Errors

```bash
# Reset migrations (development only!)
python manage.py migrate todos zero
python manage.py migrate
```

### Static Files Not Loading

```bash
python manage.py collectstatic --clear --noinput
```

### Database Locked

```bash
rm db.sqlite3
python manage.py migrate
```

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | List all tasks |
| GET | `/task/create/` | Create task form |
| POST | `/task/create/` | Create new task |
| GET | `/task/<id>/` | View task details |
| GET | `/task/<id>/edit/` | Edit task form |
| POST | `/task/<id>/edit/` | Update task |
| GET | `/task/<id>/delete/` | Delete confirmation |
| POST | `/task/<id>/delete/` | Delete task |
| POST | `/task/<id>/toggle/` | Toggle task completion |

---

## 🔧 Technology Stack & Why Each Choice

### Backend: Django 4.2.8
- **Why**: Industry standard, excellent documentation, built-in security features
- **Learn**: Models, views, forms, migrations, admin panel
- **Real-world**: Used by Instagram, Spotify, Pinterest

### Frontend: Bootstrap 5.3
- **Why**: Mobile-first, responsive design, minimal custom CSS needed
- **Learn**: Grid system, components, utilities
- **Real-world**: Used by thousands of production sites

### Database: SQLite / PostgreSQL
- **Why**: SQLite for development simplicity, PostgreSQL for production scalability
- **Learn**: Database design, relationships, migrations
- **Real-world**: PostgreSQL used by Uber, Netflix, Spotify

### Server: Gunicorn
- **Why**: Production-grade WSGI server, reliable, used with nginx
- **Learn**: WSGI specification, server architecture
- **Real-world**: Industry standard for Django deployments

### Containerization: Docker
- **Why**: Consistent environment across development/production, easy deployment
- **Learn**: Docker concepts, container orchestration
- **Real-world**: Foundation of modern DevOps

---

## 💡 Key Design Patterns

### Model-View-Template (MVT)
Django's architecture separates concerns:
- **Models** (`models.py`) - Database schema and business logic
- **Views** (`views.py`) - Request handling and data processing
- **Templates** (`templates/`) - HTML rendering

### Class-Based Views (CBV)
This project uses CBVs for:
- **Code reusability** - Less repetition
- **Scalability** - Easy to extend
- **Maintainability** - Clear structure
- **Best practice** - Recommended by Django community

### Form Validation
Multiple layers of validation:
- HTML5 validation (browser-level)
- Django form validation (form-level)
- Model validation (model-level)

---

## 📊 Performance & Best Practices

### Implemented
- ✅ Django ORM (prevents SQL injection)
- ✅ CSRF protection
- ✅ XSS prevention (template escaping)
- ✅ Static file optimization (WhiteNoise compression)
- ✅ Database indexing ready
- ✅ Environment variable security

### Tips for Production
- Use PostgreSQL instead of SQLite
- Enable DEBUG=False
- Use HTTPS/SSL
- Set up monitoring
- Regular backups
- Use Redis for caching

---

## 🚀 Deployment Comparison

| Platform | Difficulty | Cost | Best For |
|----------|-----------|------|----------|
| **Heroku** | Very Easy | ~$7/mo | Beginners, MVPs |
| **Docker** | Medium | Variable | Full control |
| **AWS EC2** | Hard | ~$5-50/mo | Scalability |
| **PythonAnywhere** | Easy | ~$5-50/mo | Learning |
| **DigitalOcean** | Medium | ~$5-20/mo | Balance |

Each option is documented in [DEPLOYMENT.md](./DEPLOYMENT.md)

---

## 🎯 Next Steps After Running

### Beginner
1. ✅ Run the application locally
2. ✅ Create, edit, delete tasks
3. ✅ Explore the admin panel
4. ✅ Read the code comments

### Intermediate
1. ✅ Add new fields to the Task model
2. ✅ Create custom template filters
3. ✅ Add unit tests
4. ✅ Deploy to a testing platform

### Advanced
1. ✅ Implement user authentication
2. ✅ Add task categories/tags
3. ✅ Build a REST API (Django REST Framework)
4. ✅ Deploy to production with monitoring

---

## 📚 Additional Resources

### Django Learning
- [Django Official Documentation](https://docs.djangoproject.com/en/4.2/)
- [Real Python Django Tutorials](https://realpython.com/tutorials/django/)
- [Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x) - Best practices book

### Bootstrap & Frontend
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [MDN Web Docs](https://developer.mozilla.org/en-US/docs/Learn)

### Deployment & DevOps
- [Django Deployment Checklist](https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/)
- [Docker for Python Developers](https://docker-curriculum.com/)

### Community
- [Django Forum](https://forum.djangoproject.com/)
- [Stack Overflow Django Tag](https://stackoverflow.com/questions/tagged/django)
- [r/django on Reddit](https://www.reddit.com/r/django/)

---

## 🐛 Common Issues & Solutions

### "ModuleNotFoundError: No module named 'django'"
**Solution**: Activate virtual environment and run `pip install -r requirements.txt`

### "Port 8000 already in use"
**Solution**: Run on different port: `python manage.py runserver 8001`

### "No such table: todos_task"
**Solution**: Run migrations: `python manage.py migrate`

### "Static files not loading"
**Solution**: Run `python manage.py collectstatic --noinput`

More solutions in [SETUP_GUIDE.md](./SETUP_GUIDE.md)

---

## ⭐ Show Your Support

If this project helped you learn Django:
- **Star** the repository ⭐
- **Share** with other learners
- **Fork** and improve it
- **Contribute** improvements back

Your feedback helps make this better for everyone!

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Ideas
- Add more features (categories, priorities, recurring tasks)
- Improve documentation with more examples
- Add comprehensive unit tests
- Optimize database queries
- Add REST API endpoints
- Create video tutorials
- Translate documentation

---

## License

This project is open source and available under the MIT License.

---

## Support

For issues, questions, or suggestions:
1. **Check existing issues** on GitHub
2. **Search Stack Overflow** for similar problems
3. **Open a new issue** with clear description
4. **Provide details**: Python version, error message, steps to reproduce

---

## Acknowledgments

Built with best practices from:
- **Django Community** - Excellent documentation
- **Two Scoops of Django** - Industry best practices
- **Real Python** - Quality tutorials
- **Bootstrap Team** - Responsive framework
