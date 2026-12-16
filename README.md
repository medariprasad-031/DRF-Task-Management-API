# Django REST Framework – Task Management API

A RESTful Task Management API built using **Python, Django, and Django REST Framework**.

## Features

- User registration and token authentication
- User-specific task management
- Create, retrieve, update, and delete tasks (CRUD)
- Task categories and priority management
- Search tasks by title
- Filter tasks by category and priority
- Sort tasks using ordering
- Pagination
- Custom serializer validation
- API permissions and ownership security
- Automated API tests

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Token Authentication
- Git and GitHub
- Postman

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate into the project:

   ```bash
   cd DRF-Project
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate it on Windows:

   ```powershell
   venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   pip install django djangorestframework
   ```

6. Configure your Django environment variables, including `DJANGO_SECRET_KEY`.

7. Apply migrations:

   ```bash
   python manage.py migrate
   ```

8. Start the development server:

   ```bash
   python manage.py runserver
   ```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register/` | Register user |
| POST | `/api/login/` | Login user |
| GET | `/api/tasks/` | List tasks |
| POST | `/api/tasks/` | Create task |
| GET | `/api/tasks/<id>/` | Retrieve task |
| PUT | `/api/tasks/<id>/` | Update task |
| PATCH | `/api/tasks/<id>/` | Partially update task |
| DELETE | `/api/tasks/<id>/` | Delete task |

## Testing

Run automated tests:

```bash
python manage.py test tasks
```

## Author

**Medari Prasad**

GitHub: https://github.com/medariprasad-031
