# 🔐 FastAPI JWT Authentication API

A secure authentication API built with FastAPI featuring user registration, login, password hashing, JWT token generation, MongoDB integration, and interactive Swagger documentation.

---

## 🚀 Features

* User Registration (Signup)
* User Login
* JWT Access Token Generation
* Password Hashing using bcrypt
* MongoDB Database Integration
* Input Validation with Pydantic
* Interactive Swagger UI Documentation
* Clean Project Structure

---

## 🛠️ Tech Stack

* FastAPI
* MongoDB
* Pydantic
* python-jose (JWT)
* Passlib (bcrypt)
* Uvicorn

---

## 📂 Project Structure

```text
fastApiPractice/
│
├── main.py
├── models.py
├── database.py
├── requirements.txt
├── .gitignore
│
└── utils/
    ├── jwt.py
    └── security.py
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/deepak-1022/FastAPI_LoginJWT.git
cd FastAPI_LoginJWT
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Server

```bash
uvicorn main:app --reload
```

---

## 📖 API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Redoc:

```text
http://127.0.0.1:8000/redoc
```

---

## 🔑 Authentication Flow

1. User signs up
2. Password is hashed and stored
3. User logs in
4. JWT token is generated
5. Token can be used for protected routes

---

## 📌 Endpoints

### Signup

```http
POST /api/v1/signup
```

### Login

```http
POST /api/v1/login
```

---

## 🧪 Sample Login Request

```json
{
  "email": "user@gmail.com",
  "password": "password123"
}
```

---

## 👨‍💻 Author

Deepak

Built while learning FastAPI Authentication and JWT.
