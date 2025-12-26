# Retail Connect

API RESTful para gerenciamento de dados de varejo (usuários, clientes, produtos, etc.)

## 🚀 Tecnologias Utilizadas

### **FastAPI**
Framework web moderno e de alta performance para construção de APIs com Python. Escolhido por:
- Validação automática de dados com Pydantic
- Documentação automática (Swagger/OpenAPI)
- Alta performance
- Suporte nativo a async/await

### **SQLAlchemy**
ORM para Python:
- Abstração do banco de dados
- Facilita migrations e versionamento do schema
- Proteção contra SQL injection

### **Pydantic**
Validação de dados usando Python type hints:
- Validação automática de request/response
- Serialização/deserialização de dados
- Documentação clara dos schemas
- Erros descritivos para o usuário

## 📁 Estrutura do Projeto

```
src/
├── models/         # Modelos do banco (SQLAlchemy)
├── schemas/        # Validação de dados (Pydantic)
├── repositories/   # Camada de acesso aos dados (CRUD)
├── services/       # Regras de negócio
├── routes/         # Endpoints da API
├── database.py     # Configuração do banco
└── app.py          # Ponto de entrada
```

### Por que esta estrutura?

**Separação de Responsabilidades (Clean Architecture)**
- **Models**: Define a estrutura do banco de dados
- **Schemas**: Valida entrada/saída de dados da API
- **Repositories**: Isola operações de banco (facilita testes e mudanças)
- **Services**: Contém lógica de negócio (reutilizável)
- **Routes**: Define apenas os endpoints HTTP

**Vantagens:**
- ✅ Manutenção facilitada
- ✅ Reutilização de código 
- ✅ Escalabilidade
- ✅ Responsabilidades bem definidas

## 🔧 Configuração

### Pré-requisitos
- Python 3.8+
- PostgreSQL 12+

### Instalação

1. Clone o repositório:
```bash
git clone <repository-url>
cd zenir-tecnical-project
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure as variáveis de ambiente no arquivo `.env`:
```env
API_PORT=8000
DATABASE_URL=postgresql://user:password@localhost:5432/database_name
```

5. Execute as migrations do banco de dados:
```bash
# Comando será adicionado quando configurarmos Alembic
```

6. Inicie o servidor:
```bash
uvicorn src.app:app --reload --port 8000
```

7. Acesse a documentação interativa:
```
http://localhost:8000/docs
```

## 📝 Desenvolvimento

### Adicionar um novo recurso

1. Crie o modelo em `src/models/`
2. Defina os schemas em `src/schemas/`
3. Implemente o repository em `src/repositories/`
4. Adicione a lógica no service em `src/services/`
5. Crie as rotas em `src/routes/`
6. Registre as rotas no `app.py`

## 📚 Documentação da API

A documentação interativa estará disponível em:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🧪 Testes

```bash
# Comando será adicionado quando configurarmos pytest
pytest
```

## 📄 Licença

Este projeto está sob a licença MIT.