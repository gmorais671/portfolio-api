# Portfolio API

API backend para o portfólio pessoal de Gabriel Morais, construída com FastAPI, SQLAlchemy e integração de autenticação JWT e envio de e-mails via Gmail.

## Tecnologias

- Python 3.14+
- FastAPI
- SQLAlchemy (SQLite para desenvolvimento)
- Pydantic
- JWT para autenticação
- FastAPI-Mail para envio de e-mails
- Docker (opcional para deploy)

## Funcionalidades

- Registro e login de usuários com segurança JWT
- Endpoint protegido para envio automático do currículo por e-mail
- Validação e persistência dos leads no banco de dados
- Configuração via variáveis de ambiente (`.env`)

## Como rodar localmente

1. Clone o repositório:

  ```bash
  git clone https://github.com/seu-usuario/portfolio-api.git
  cd portfolio-api

1. Clone o repositório:

  ```bash
  git clone https://github.com/seu-usuario/portfolio-api.git
  cd portfolio-api
