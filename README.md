# DRF CRUD API - Gerenciamento de Produtos

**Autor:** Altamir Martins
**Descrição:** API REST construída com Django + Django REST Framework para gerenciar produtos (atividade de backend).

## Tecnologias
- Django
- Django REST Framework
- SQLite

## Como rodar
1. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Aplique as migrações e inicie o servidor:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```

## Endpoints
- GET /api/produtos/
- POST /api/produtos/
- GET /api/produtos/<id>/
- PUT /api/produtos/<id>/
- DELETE /api/produtos/<id>/

## Funcionalidades
- CRUD completo usando ViewSet do DRF
- Banco SQLite padrão
- Testes automatizados com Django TestCase/APITestCase
