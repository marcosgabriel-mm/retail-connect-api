# Retail Connect

Uma solução de backend robusta desenvolvida para gerenciar o ecossistema de operações de mercado. A API gerencia de forma centralizada o fluxo entre Usuários, Lojas e Produtos, com um diferencial estratégico focado na gestão de inventário.

## 🚀 Tecnologias Utilizadas

### **FastAPI**
A escolha pelo **FastAPI** se dá pela sua agilidade no desenvolvimento. Além disso, há o suporte nativo a operações assincronas que é ideal para esse tipo de aplicação, que o sistema não pode travar. Outrossim, é a geração automatica de documentação via **Swagger UI**, que facilita os teste das rotas sem a necessidade de ferramentas externas.

### **SQLAlchemy**
A utilização do **SQLAlchemy** foi para ter uma abstração do banco de dados, desse modo protegendo contra *SQL injection*. Além disso permitiu isolar a logica de acesso ao banco de dados de outros componentes do sistema, além de também facilitar a gestão de relacionamentos entre tabelas.

### **Pydantic**
O **Pydantic** foi fundamental para garantir o **contrato de dados**. Usado para validar os inputs antes mesmo de processá-los. Desse modo, podendo garantir que preços, nomes ou campos sspecíficos sejam precisos e sigam o padrão esperado, evitando a inseção de dados errados ou inválidos no banco de dados.

### **Bcrypt**
Mesmo não tendo login, decidi por colocar essa biblioteca por padrão de segurança em senhas. Por padrões nas tabelas de usuário decidi colocar senha e criptografá-las para proteger as informações do usuário.

## 📁 Estrutura do Projeto

```
src/
├── models/         # Modelos do banco
├── schemas/        # Validação de dados
├── repositories/   # Camada de acesso aos dados
├── services/       # Regras de negócio
├── routes/         # Endpoints da API
├── database.py     # Configuração do banco
└── app.py          # Ponto de entrada
```

### Por que esta estrutura?

**Separação de Responsabilidades (Clean Architecture)**
- **Models**: Define a estrutura do banco de dados
- **Schemas**: Valida entrada/saída de dados da API
- **Repositories**: Isola operações de banco
- **Services**: Contém lógica de negócio
- **Routes**: Define apenas os endpoints HTTP

## 🔧 Configuração

### Pré-requisitos
- Python 3.8+
- PostgreSQL 12+

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/marcosgabriel-mm/retail-connect-api.git
cd retail-connect-api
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

5. Inicie o servidor:
```
uvicorn src.app:app --port 8000
```

## 📚 Documentação da API

A documentação interativa estará disponível em:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`