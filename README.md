# API de Controle de Despesas - Solução do Desafio Backend IUPI

API REST para controle de despesas construída com Django e Django REST Framework (DRF). Este projeto implementa um sistema CRUD completo para transações financeiras com autenticação JWT, isolamento por usuário, paginação e recursos de filtragem.

## Stack Tecnológica

- **Python 3.12+**
- **Django 5.x**
- **Django REST Framework (DRF)**
- **djangorestframework-simplejwt** (Autenticação JWT)
- **SQLite** (Banco de Dados)
- **uv** (Gerenciador de Pacotes)

## Funcionalidades Implementadas

### Requisitos Básicos (Obrigatórios)
- CRUD completo para transações
- Validação de campos (amount > 0, type in ['income', 'expense'])
- Filtragem por descrição (busca parcial, case-insensitive) e tipo
- Endpoint de resumo `/summary/`

### Requisitos Bônus (Opcionais)
- **Paginação**: 10 itens por página
- **Autenticação JWT**: 
  - Autenticação baseada em tokens com access/refresh tokens
  - Endpoints protegidos (requerem `Authorization: Bearer <token>`)
  - Isolamento por usuário (usuários veem apenas suas próprias transações)
- **Endpoint de login**: `POST /login/` retorna tokens JWT

## Instalação

### 1. Clonar o Repositório

```
git clone https://github.com/lsalatiel/venha-estagiar-na-iupi-backend.git
cd venha-estagiar-na-iupi-backend
```

### 2. Instalar Dependências

#### Opção 1: Usando UV

```bash
# Instalar dependências
uv sync
```

#### Opção 2: Usando Pip

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
source .venv/bin/activate

# Instalar dependências
pip install django djangorestframework djangorestframework-simplejwt
```

### 3. Preparar o Banco de Dados

Execute as migrações para criar o schema do banco de dados:

```bash
# Aplicar migrações ("uv run" pode ser substituido por "python")
uv run manage.py migrate
```

### 4. Criar um Usuário

Crie um usuário para testar a API:

```bash
# Criar um superusuário (acesso admin)
uv run manage.py createsuperuser
```

### 5. Executar o Servidor de Desenvolvimento

```bash
uv run manage.py runserver
```

## Endpoints da API

### Autenticação

#### Login (Obter Token JWT)
```http
POST /login/
Content-Type: application/json

{
  "username": "testuser",
  "password": "testpass123"
}
```

**Resposta (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Use o token de acesso nas requisições subsequentes:**
```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

### Transações (Todas requerem autenticação)

#### 1. Criar Transação
```http
POST /transactions/
Authorization: Bearer <token>
Content-Type: application/json

{
  "description": "Salário",
  "amount": 5000.00,
  "type": "income",
  "date": "2025-12-01"
}
```

**Resposta (201 Created):**
```json
{
  "id": 1,
  "description": "Salário",
  "amount": "5000.00",
  "type": "income",
  "date": "2025-12-01"
}
```

#### 2. Listar Transações (com Filtros e Paginação)
```http
GET /transactions/
GET /transactions/?description=café
GET /transactions/?type=expense
GET /transactions/?type=expense&description=café
Authorization: Bearer <token>
```

**Resposta (200 OK):**
```json
{
  "count": 25,
  "next": "http://localhost:8000/transactions/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "description": "Salário",
      "amount": "5000.00",
      "type": "income",
      "date": "2025-12-01"
    }
  ]
}
```

#### 3. Obter Transação Específica
```http
GET /transactions/1/
Authorization: Bearer <token>
```

**Resposta (200 OK):** Objeto da transação  
**Resposta (404 Not Found):** Se a transação não existe ou pertence a outro usuário

#### 4. Atualizar Transação
```http
PUT /transactions/1/
Authorization: Bearer <token>
Content-Type: application/json

{
  "description": "Salário Atualizado",
  "amount": 5500.00,
  "type": "income",
  "date": "2025-12-01"
}
```

**Resposta (200 OK):** Objeto da transação atualizado

#### 5. Deletar Transação
```http
DELETE /transactions/1/
Authorization: Bearer <token>
```

**Resposta (204 No Content)**

#### 6. Obter Resumo
```http
GET /summary/
Authorization: Bearer <token>
```

**Resposta (200 OK):**
```json
{
  "total_income": "15000.00",
  "total_expense": "4500.00",
  "net_balance": "10500.00"
}
```

## Testando a API

Use **Postman** ou **Insomnia** para testar a API:

1. Envie `POST /login/` para obter seu token JWT
2. Copie o token `access`
3. Adicione o header `Authorization: Bearer <token>` em todas as requisições de transações
4. Teste as operações CRUD

## Estrutura do Projeto

```
venha-estagiar-na-iupi-backend/
├── api/
│   ├── migrations/        # Migrações do banco de dados
│   ├── models.py          # Model Transaction
│   ├── serializers.py     # Serializers DRF com validação
│   ├── views.py           # ViewSet com filtragem e endpoint de resumo
│   └── urls.py            # Rotas da API
├── expense_controller/
│   ├── settings.py        # Configurações Django (JWT, paginação)
│   └── urls.py            # Configuração principal de URLs
├── manage.py
├── pyproject.toml         # Dependências uv
└── README.md
```
