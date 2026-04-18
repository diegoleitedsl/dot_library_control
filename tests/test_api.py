import os
import sys

# Garante que o Python ache main.py e databases/
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from main import app
from databases.database import create_table

# Inicializa o banco de testes
create_table()

client = TestClient(app)

BOOKINFO = {
    "title": "Library API",
    "author": "Diego Silva Leite",
    "published_at": "2026-04-16",
    "summary": "Coding sample."
}

def test_register_book():
    "Cadastrar Livro."
    response = client.post("/books/", json=BOOKINFO)
    assert response.status_code == 201
    assert response.json()["title"] == BOOKINFO["title"]

def test_get_by_title():
    "Pesquisa pelo nome do livro."
    client.post("/books/", json=BOOKINFO)
    response = client.get("/books/?title=Library")
    assert response.status_code == 200

def test_get_by_author():
    "Pesquisar pelo autor do livro."
    client.post("/books/", json=BOOKINFO)
    response = client.get("/books/?author=Silva")
    assert response.status_code == 200

def test_get_not_registered_book():
    "Pesquisando um livro inexistente."
    response = client.get("/books/?title=THEBOOKISONTHETABLE")
    assert response.status_code == 404

def test_get_by_id():
    "Busca pelo ID."
    post = client.post("/books/", json=BOOKINFO)
    book_id = post.json()["id"]
    response = client.get(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json()["id"] == book_id