# User Registration API 🚀

API REST para cadastro e autenticação de usuários, feita durante o bootcamp da **DIO** com ajuda de IA.

---

## Sobre o projeto

Esse projeto foi desenvolvido como parte do meu aprendizado no bootcamp da DIO. Usei IA como ferramenta de apoio pra acelerar o desenvolvimento e entender melhor como estruturar uma API em Python, mas fui acompanhando cada parte do código e testando tudo na prática.

É um projeto simples mas completo, com cadastro de usuários, login com JWT e CRUD básico. Perfeito pra quem tá começando e quer ver como uma API real é organizada.

---

## O que a API faz

- Cadastro de usuários com validação de senha
- Login com geração de token JWT
- Listagem, busca, edição e exclusão de usuários
- Controle de permissões (admin vs usuário comum)
- Documentação automática via Swagger

---

## Tecnologias usadas

- Python 3.12+
- FastAPI
- SQLAlchemy
- Pydantic v2
- JWT (python-jose)
- bcrypt (passlib)
- SQLite

---

## Como rodar

bash
# Clone o repositório
git clone <seu-repo>
cd user_api

# Crie o ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows

# Instale as dependências
pip install -r requirements.txt

# Rode o servidor
python -m uvicorn main:app --reload
```

Acesse: http://localhost:8000/docs

---

## Aprendizados

- Como estruturar uma API com separação de responsabilidades (routers, services, schemas, models)
- Autenticação com JWT na prática
- Hash de senhas com bcrypt
- Validação de dados com Pydantic

---

## Autor

**Pablo** — estudante na DIO 🎓  
Projeto desenvolvido com apoio de IA como ferramenta de aprendizado.
