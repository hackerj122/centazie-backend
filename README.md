# Centazie Backend

This is the Django REST Framework backend for the Centazie Notes application. It provides authentication (via JWT) and a fully-featured Notes API.

## Features

- **JWT Authentication:** Secure user registration and login with access and refresh tokens.
- **Structured API Responses:** All API responses (success and error) follow a consistent `{ status, message, data }` format for easy frontend integration.
- **Notes Management:** CRUD operations for user-specific notes. Users can only access and modify their own notes.
- **Auto-generated Documentation:** Swagger UI and ReDoc integration for easy API exploration and testing.

## Prerequisites

- Python 3.10+
- MySQL Server

## Setup Instructions

### 1. Clone & Environment Setup

Clone the repository and navigate into the project directory. Then, activate your virtual environment (if not already created):

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```
*(Note: Ensure `django`, `djangorestframework`, `djangorestframework-simplejwt`, `django-cors-headers`, `drf-spectacular`, and `mysqlclient` are installed).*

### 3. Database Configuration

Create a MySQL database named `centazie_db`.

Update the `DATABASES` configuration in `centazie/settings.py` with your MySQL credentials:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'centazie_db',
        'USER': 'root', # your db user
        'PASSWORD': 'password', # your db password
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}
```

### 4. Migrations

Apply the database migrations to create the necessary tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)

Create an admin account to access the Django admin panel (`/admin/`):

```bash
python manage.py createsuperuser
```

### 6. Run the Server

Start the development server:

```bash
python manage.py runserver
```

The server will be available at `http://127.0.0.1:8000/`.

## API Documentation

- **Swagger UI:** `http://127.0.0.1:8000/api/docs/`
- **ReDoc:** `http://127.0.0.1:8000/api/redoc/`
- **OpenAPI Schema (JSON/YAML):** `http://127.0.0.1:8000/api/schema/`

For specific endpoint details tailored for frontend integration, please refer to the `api_documentation.md` file located in the root directory.
