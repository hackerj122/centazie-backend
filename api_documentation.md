# Centazie API Documentation (v1.0.0)

This document contains the required API details to connect the Flutter Mobile App to the Centazie Django Backend.

> **Base URL:** `http://127.0.0.1:8000/api/`

---

## Global Response Structure

All endpoints (unless otherwise specified) respond using the following structured JSON format natively.

**Success Structure (HTTP 200 / 201)**
```json
{
    "status": "success",
    "message": "...",
    "data": { }
}
```

**Error Structure (HTTP 400+)**
```json
{
    "status": "error",
    "message": "Error details here",
    "data": null // or validation error fields
}
```

---

## 1. Authentication Endpoints

### 1.1 Register User
Register a new user to the system. Returns JWT tokens upon successful registration.

- **URL:** `accounts/register/`
- **Method:** `POST`
- **Auth Required:** No

**Request Body (JSON):**
```json
{
    "username": "johndoe",
    "email": "johndoe@example.com",
    "password": "securepassword123",
    "first_name": "John",
    "last_name": "Doe"
}
```

**Success Response (HTTP 201 Created):**
```json
{
    "status": "success",
    "message": "Registration successful",
    "data": {
        "user": {
            "id": 1,
            "username": "johndoe",
            "email": "johndoe@example.com",
            "first_name": "John",
            "last_name": "Doe"
        },
        "tokens": {
            "refresh": "eyJhbGci...<refresh_token>",
            "access": "eyJhbGci...<access_token>"
        }
    }
}
```

---

### 1.2 Login User
Authenticate an existing user to retrieve JWT tokens.

- **URL:** `accounts/login/`
- **Method:** `POST`
- **Auth Required:** No

**Request Body (JSON):**
```json
{
    "username": "johndoe",
    "password": "securepassword123"
}
```

**Success Response (HTTP 200 OK):**
```json
{
    "status": "success",
    "message": "Login successful",
    "data": {
        "user": {
            "id": 1,
            "username": "johndoe",
            "email": "johndoe@example.com",
            "first_name": "John",
            "last_name": "Doe"
        },
        "tokens": {
            "refresh": "eyJhbGci...<refresh_token>",
            "access": "eyJhbGci...<access_token>"
        }
    }
}
```

---

### 1.3 Refresh Token
Exchange a valid refresh token for a new access token.

- **URL:** `accounts/token/refresh/`
- **Method:** `POST`
- **Auth Required:** No

**Request Body (JSON):**
```json
{
    "refresh": "eyJhbGci...<refresh_token>"
}
```

**Success Response (HTTP 200 OK):**
```json
{
    "status": "success",
    "message": "Success",
    "data": {
        "access": "eyJhbGci...<new_access_token>"
    }
}
```

---

## 2. Notes Endpoints

All Notes endpoints require the `Authorization` header containing the user's active JWT access token.
> `Authorization: Bearer <access_token>`

### 2.1 Get All Notes
Retrieve all notes belonging to the authenticated user.

- **URL:** `notes/`
- **Method:** `GET`
- **Auth Required:** Yes

**Success Response (HTTP 200 OK):**
```json
{
    "status": "success",
    "message": "Success",
    "data": [
        {
            "id": 1,
            "title": "My first note",
            "content": "This is the content of the note",
            "created_at": "2024-05-18T10:30:00Z",
            "updated_at": "2024-05-18T10:30:00Z"
        },
        {
            "id": 2,
            "title": "Grocery List",
            "content": "Milk, Eggs, Bread",
            "created_at": "2024-05-19T14:15:00Z",
            "updated_at": "2024-05-19T14:15:00Z"
        }
    ]
}
```

---

### 2.2 Create Note
Create a new note for the authenticated user.

- **URL:** `notes/`
- **Method:** `POST`
- **Auth Required:** Yes

**Request Body (JSON):**
```json
{
    "title": "Meeting Notes",
    "content": "Discussed the new Flutter app design."
}
```

**Success Response (HTTP 201 Created):**
```json
{
    "status": "success",
    "message": "Success",
    "data": {
        "id": 3,
        "title": "Meeting Notes",
        "content": "Discussed the new Flutter app design.",
        "created_at": "2024-05-20T09:00:00Z",
        "updated_at": "2024-05-20T09:00:00Z"
    }
}
```

---

### 2.3 Get Specific Note
Retrieve the details of a specific note by its ID.

- **URL:** `notes/{id}/`
- **Method:** `GET`
- **Auth Required:** Yes

**Success Response (HTTP 200 OK):**
```json
{
    "status": "success",
    "message": "Success",
    "data": {
        "id": 3,
        "title": "Meeting Notes",
        "content": "Discussed the new Flutter app design.",
        "created_at": "2024-05-20T09:00:00Z",
        "updated_at": "2024-05-20T09:00:00Z"
    }
}
```

---

### 2.4 Update Specific Note
Update an existing note (fully or partially using `PUT` or `PATCH` respectively).

- **URL:** `notes/{id}/`
- **Method:** `PUT` or `PATCH`
- **Auth Required:** Yes

**Request Body (JSON):**
```json
{
    "title": "Updated Meeting Notes",
    "content": "Discussed the new Flutter app design and API backend."
}
```

**Success Response (HTTP 200 OK):**
```json
{
    "status": "success",
    "message": "Success",
    "data": {
        "id": 3,
        "title": "Updated Meeting Notes",
        "content": "Discussed the new Flutter app design and API backend.",
        "created_at": "2024-05-20T09:00:00Z",
        "updated_at": "2024-05-20T09:30:00Z"
    }
}
```

---

### 2.5 Delete Specific Note
Delete an existing note belonging to the authenticated user.

- **URL:** `notes/{id}/`
- **Method:** `DELETE`
- **Auth Required:** Yes

**Success Response (HTTP 204 No Content):**
No content returned upon successful deletion.

---

## Testing Interactive Documentation
If your backend is running locally, you can view this API schema and test it live through the Swagger UI:
`http://127.0.0.1:8000/api/docs/`
