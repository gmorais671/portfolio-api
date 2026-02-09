# main.py
from datetime import timedelta
import os
import traceback

from fastapi import FastAPI, Depends, HTTPException, status, BackgroundTasks
from fastapi.security import OAuth2PasswordRequestForm
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import text

import anyio
from email.message import EmailMessage
import smtplib

import models
import schemas
import auth
import crud
from database import engine, get_db
from config import settings

# Create all tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portfolio API", description="Backend for my portfolio website")


# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Em produção, você trocará "*" pela URL do seu site
    allow_credentials=True,
    allow_methods=["*"], # Permite POST, GET, OPTIONS, etc.
    allow_headers=["*"], # Permite todos os headers (como o Authorization do Token)
)

# Mail configuration (MailConfig should read from env vars)
conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    MAIL_DEBUG=settings.MAIL_DEBUG,
)

@app.get("/")
def read_root():
    return {"message": "Portfólio API - Status: Online"}

@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": f"error: {str(e)}"}

# Register user
@app.post("/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    return crud.create_user(db=db, user=user)

# Token (login) endpoint using OAuth2 form data
@app.post("/auth/token", response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = auth.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(data={"sub": user.email}, expires_delta=access_token_expires)
    return {"access_token": access_token, "token_type": "bearer"}

# Protected route: current user
@app.get("/users/me", response_model=schemas.UserResponse)
def read_users_me(current_user: models.User = Depends(auth.get_current_user)):
    return current_user

async def _send_cv_email_async(email: str):
    cv_path = "curriculo.pdf"
    if not os.path.exists(cv_path):
        print(f"DEBUG: Arquivo não encontrado em: {os.path.abspath(cv_path)}")
        raise FileNotFoundError("CV file not found")

    # Função síncrona que monta e envia o email (vai rodar em thread pool)
    def send_sync():
        try:
            msg = EmailMessage()
            msg["Subject"] = "Aqui está o CV que você solicitou! 🚀"
            msg["From"] = settings.MAIL_FROM
            msg["To"] = email
            msg.set_content("Olá!\n\nConforme solicitado, segue em anexo meu currículo.\n\nAtenciosamente,\nGabriel")

            # Anexo em binário (leitura correta)
            with open(cv_path, "rb") as f:
                data = f.read()
            # Detecte tipo por extensão: application/pdf
            msg.add_attachment(data, maintype="application", subtype="pdf", filename=os.path.basename(cv_path))

            # Conexão SMTP com STARTTLS (Gmail)
            with smtplib.SMTP(settings.MAIL_SERVER, settings.MAIL_PORT) as smtp:
                smtp.ehlo()
                if settings.MAIL_STARTTLS:
                    smtp.starttls()
                    smtp.ehlo()
                smtp.login(settings.MAIL_USERNAME, settings.MAIL_PASSWORD)
                smtp.send_message(msg)
            print(f"DEBUG: E-mail enviado via smtplib para {email}")
        except Exception:
            print("ERROR: falha ao enviar via smtplib:")
            traceback.print_exc()
            raise

    # Rode a função bloqueante no thread pool
    await anyio.to_thread.run_sync(send_sync)

# Endpoint to trigger CV send (protected)
@app.post("/send-cv", status_code=status.HTTP_202_ACCEPTED)
def send_cv(background_tasks: BackgroundTasks, current_user: models.User = Depends(auth.get_current_user)):
    cv_path = "curriculo.pdf"
    if not os.path.exists(cv_path):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="CV file not found")

    # Schedule background task (FastAPI will await async function properly)
    background_tasks.add_task(_send_cv_email_async, current_user.email)
    return {"message": "CV enviado com sucesso! Verifique sua caixa de entrada."}