# Kraken API - Backend

API do noWaste com FastAPI, PostgreSQL, Docker e Traefik.

## Autenticação e sincronização

Em produção a API atende em `https://api.krakensssg.com`. O backend usa
`FIREBASE_PROJECT_ID` para verificar os tokens do Firebase Authentication.

- `GET /health` informa se o processo da API está respondendo.
- `GET /users/me` retorna o identificador da sessão Firebase.
- `POST /sync` sincroniza a lista completa para o dispositivo da conta.

O app deve restaurar a sessão Firebase ao iniciar. Na primeira utilização pode
criar uma conta anônima. Envie o ID token em
`Authorization: Bearer <token>` em `/users/me` e `/sync`.
O corpo de `/sync` continua usando `items`, `pushToken`, `userName` e
`alertDays`. O `pushToken` é o destino das notificações.

Sem token válido, a API responde `401`. Um dispositivo já registrado sem
identidade verificada ou associado a outra conta retorna `409`.
Os dados legados requerem migração com verificação de titularidade.

## Como subir a aplicação

```bash
docker network create traefik-public
docker compose -f docker-compose.traefik.yml -f docker-compose.yml up -d --build
```

A documentação interativa está em [Swagger UI](https://api.krakensssg.com/docs).

## Estrutura do Projeto

```
app/
├── __init__.py          # Torna app um pacote Python
├── main.py              # Aplicação principal FastAPI
├── database.py          # Configuração do banco PostgreSQL
├── models.py            # Modelos do banco de dados
├── schemas.py           # Modelos de entrada/saída da API
├── crud.py              # Operações do banco de dados
└── requirements.txt     # Dependências Python
```

## Tecnologias

- **FastAPI** - Framework web moderno e rápido
- **PostgreSQL** - Banco de dados relacional
- **SQLAlchemy** - ORM para Python
- **Docker** - Containerização
- **Traefik** - Proxy reverso e balanceador de carga
- **Pydantic** - Validação de dados

## Desenvolvimento

Para adicionar novos campos ao usuário:

1. Edite `app/models.py` - adicione colunas na tabela
2. Edite `app/schemas.py` - adicione campos nos modelos de entrada/saída
3. Edite `app/crud.py` - atualize as funções se necessário

A estrutura está preparada para expansão fácil!
