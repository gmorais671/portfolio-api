# 🚀 Portfolio API

Backend API for Gabriel Morais' personal portfolio, built with FastAPI, SQLAlchemy, JWT authentication, and Gmail integration for automated email delivery.

## 🛠 Technologies

- Python 3.14+
- FastAPI
- SQLAlchemy (SQLite for development)
- Pydantic
- JWT for Authentication
- Argon2 for Password Hashing
- FastAPI-Mail for Email Integration
- Docker (Optional for deployment)

## ✨ Features

- User registration and login with JWT security
- Protected endpoint for automated resume (CV) delivery via email
- Lead validation and persistence in the database
- Configuration via environment variables (`.env`)

---

## ▶️ Prerequisites

- Python 3.10+ (3.14 recommended)
- Git
- (Optional) Docker, if you wish to run via container

---

## 🧭 How to run locally (Windows / Linux / macOS)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name

2. **Create and activate a virtual environment:**
   ```bash
    # Windows (PowerShell)
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    
    # Linux / macOS
    python -m venv venv
    source venv/bin/activate
   
3. **Install dependencies:**
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt

4. **Create a file named .env in the project root with the following variables (replace with your data):**
   ```bash
    # Email (use App Password do Gmail)
    MAIL_USERNAME=seu-email@gmail.com
    MAIL_PASSWORD=sua-senha-de-app-google
    MAIL_FROM=seu-email@gmail.com
    
    # SMTP
    MAIL_SERVER=smtp.gmail.com
    MAIL_PORT=587
    MAIL_STARTTLS=True
    MAIL_SSL_TLS=False
    
    # JWT
    SECRET_KEY=uma-senha-muito-secreta-aleatoria
    ALGORITHM=HS256
    ACCESS_TOKEN_EXPIRE_MINUTES=60

5. **Start the development server:**
   ```bash
   python -m uvicorn main:app --reload

6. **API Test:**
   ```bash
   Open: http://127.0.0.1:8000/docs for the interactive documentation (Swagger UI).
