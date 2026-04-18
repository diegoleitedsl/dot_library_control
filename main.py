from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from databases.database import get_connection, create_table


# Criar na primeira execução
create_table()

app = FastAPI()

###############################################################################################################
###############################################################################################################
# Registrar novo Livro
@app.post("/books/", status_code=201)
async def new_book(book: dict):
    """
    Campos esperados:
    - title (string)
    - author (string)
    - published_at (string no formato YYYY-MM-DD)
    - summary (string)
    Retorna o livro cadastrado com o ID gerado.
    """
    # Valida se os campos obrigatórios foram enviados
    to_validate = ["title", "author", "published_at","summary"]
    for field in to_validate:
        if field not in book or not book[field]:
            raise HTTPException(
                status_code=400,
                detail=f"Campo obrigatório ausente: {field}"
            )

    conn = get_connection()
    
    # Inserir dados no banco com prepared statement
    cursor = conn.execute("""
        INSERT INTO books (title, author, published_at, summary)
        VALUES (:title, :author, :published_at, :summary)
    """, {
        "title":          book["title"],
        "author":           book["author"],
        "published_at": book["published_at"],
        "summary":          book["summary"]
    })

    conn.commit()

    # Recupera o livro inserido com o ID
    novo_livro = conn.execute(
        "SELECT * FROM books WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()

    conn.close()

    # Retorna registro do banco como JSON
    return dict(novo_livro)

############################################################################################################
############################################################################################################
#Buscar livros
@app.get("/books/")
async def get_books(
    title: str = Query(None),
    author:  str = Query(None)
):
    # Consulta livros por parte de título e/ou autor case insensitive
    conn = get_connection()
    # Monta a query dinamicamente conforme os filtros enviados
    query  = "SELECT * FROM books WHERE 1=1"
    params = []

    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")

    if author:
        query += " AND author LIKE ?"
        params.append(f"%{author}%")

    books = conn.execute(query, params).fetchall()
    conn.close()

    # Lança uma exceção se não foi encontrado nenhum livro para a busca
    if not books:
        raise HTTPException(status_code=404, detail="Nenhum livro foi encontrado.")

    # Converte cada Row para dicionário antes de retornar
    return [dict(book) for book in books]

############################################################################################################
############################################################################################################

# Busca um livro específico pelo seu ID.
@app.get("/books/{book_id}")
async def get_books_id(book_id: int):

    conn = get_connection()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()

    conn.close()

    if not book:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")

    return dict(book)