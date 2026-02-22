# Centazie Backend: How It Works & How to Add New APIs

This guide explains the architecture of the Centazie backend and provides a step-by-step tutorial on how to add a new API endpoint manually.

---

## 1. How the Code Works

The backend is built using **Django** and **Django REST Framework (DRF)**. Here is how the different pieces connect:

### The Flow of a Request
1. **URL Routing (`urls.py`)**: When a request comes in (e.g., `/api/notes/`), Django looks at `centazie/urls.py`, which routes the request to the specific app (like `notes.urls`).
2. **Views (`views.py`)**: The URL points to a View. Views handle the business logic. They decide what data to fetch from the database and what to do with incoming data.
3. **Serializers (`serializers.py`)**: Views use Serializers to convert complex data (like Django Models) into JSON that the frontend can understand, and vice versa (JSON to Models).
4. **Models (`models.py`)**: Models define the database structure (e.g., the `Note` table).
5. **Custom Renderers (`renderers.py`)**: Before the JSON is finally sent back to the user, our `CustomJSONRenderer` steps in. It wraps *every* response so that it always looks like this: `{ "status": "success", "message": "...", "data": {...} }`.

### Authentication
We use **JWT (JSON Web Tokens)** via `djangorestframework-simplejwt`. 
- Users log in to get an `access` token. 
- They must include this token in the `Authorization: Bearer <token>` header to access protected routes (like creating a Note).

---

## 2. How to Add a New API Endpoint Manually

Let's say you want to create a new API to manage **Tasks**. Here is the exact process you should follow:

### Step 1: Create the Model
First, define how the data is stored in the database. Open the app's `models.py` (e.g., `notes/models.py` or create a new app using `python manage.py startapp tasks`).

```python
# tasks/models.py
from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    title = models.CharField(max_length=255)
    is_completed = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
```
*Run `python manage.py makemigrations` and `python manage.py migrate` after creating or changing a model.*

### Step 2: Create the Serializer
Next, tell DRF how to turn this Model into JSON. Open or create `serializers.py` in your app.

```python
# tasks/serializers.py
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'title', 'is_completed', 'user']
        read_only_fields = ['user'] # User is set automatically, so the frontend doesn't send it
```

### Step 3: Create the View
Now, write the logic to handle GET, POST, PUT, DELETE requests. We use DRF's `ModelViewSet` because it handles all of this automatically!

```python
# tasks/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated] # Only logged-in users can access this

    # 1. Only return tasks that belong to the logged-in user
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

    # 2. When creating a task, automatically attach the logged-in user
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
```

### Step 4: Map the URL
Finally, connect your View to a URL so the frontend can reach it.

Open or create `urls.py` in your app:

```python
# tasks/urls.py
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

router = DefaultRouter()
router.register(r'', TaskViewSet, basename='task') # Registers /api/tasks/

urlpatterns = router.urls
```

If you created a new app, don't forget to include it in the main `centazie/urls.py`:

```python
# centazie/urls.py
urlpatterns = [
    # ... other URLs ...
    path('api/tasks/', include('tasks.urls')), # Now your tasks API is live!
]
```

### Output is Handled Automatically!
Because we set up the `CustomJSONRenderer` in `centazie/renderers.py`, you **do not** need to manually format `{ "status", "message", "data" }` in your `TaskViewSet`. 

If a user hits `GET /api/tasks/`, Django will automatically turn the response into:
```json
{
    "status": "success",
    "message": "Success",
    "data": [
        { "id": 1, "title": "Buy Milk", "is_completed": false }
    ]
}
```
