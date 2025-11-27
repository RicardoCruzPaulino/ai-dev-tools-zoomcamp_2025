# Django TODO App - Step-by-Step Setup Guide

## Step 1: Install Python and Create Virtual Environment

If you haven't installed Python 3.10+, download it from https://www.python.org

### For macOS/Linux:
```bash
# Navigate to the project directory
cd django-todo

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### For Windows:
```bash
cd django-todo
python -m venv venv
venv\Scripts\activate
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Or if using uv:
```bash
uv sync
```

## Step 3: Setup Environment Variables

The `.env` file is already created with development settings. For production, you should change:

```env
DEBUG=False
DJANGO_SECRET_KEY=your-unique-production-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

## Step 4: Initialize the Database

```bash
python manage.py migrate
```

This creates the SQLite database and all necessary tables.

## Step 5: Create Admin User

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- Username
- Email
- Password (twice for confirmation)

## Step 6: Run the Development Server

```bash
python manage.py runserver
```

You should see output like:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

## Step 7: Access the Application

Open your browser and navigate to:
- **Main App**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin (use your superuser credentials)

## Testing Features

### 1. Create a Task
- Click "New Task" button
- Enter title, description, and due date
- Click "Create Task"

### 2. View Tasks
- See all tasks on the home page
- Use filter buttons to view All, Pending, or Completed tasks

### 3. Edit a Task
- Click "Edit" button on any task
- Modify the details
- Click "Edit Task" to save

### 4. Mark Task as Complete
- Check the checkbox next to a task, OR
- Click "View" then "Mark as Completed"

### 5. Delete a Task
- Click "Delete" button
- Confirm deletion

## Troubleshooting

### Port Already in Use
If port 8000 is already in use, run:
```bash
python manage.py runserver 8001
```

### Database Issues
To reset the database:
```bash
# Delete the database file
rm db.sqlite3

# Recreate the database
python manage.py migrate

# Create a new superuser
python manage.py createsuperuser
```

### Module Not Found
Make sure your virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

## Next Steps

When ready to deploy, see the **DEPLOYMENT** section in the main README.md for:
- Heroku deployment
- PythonAnywhere hosting
- AWS EC2 deployment
- Docker containerization

## Common Commands

```bash
# Create a new migration for model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Check for deployment issues
python manage.py check --deploy

# Deactivate virtual environment
deactivate
```

## Tips

1. **Always activate your virtual environment** before working on the project
2. **Keep your .env file secret** - never commit it to version control
3. **Run migrations** after any model changes: `python manage.py makemigrations` then `python manage.py migrate`
4. **Use Django admin** to manage tasks if you prefer a GUI
5. **Check the logs** for helpful error messages when something goes wrong

Happy task managing! 🚀
