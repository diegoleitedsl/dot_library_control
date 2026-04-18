import sqlite3

# Caminho do banco de dados
DATABASE = "/app/library.db"

# Conexao com a DB
def get_connection():
    conn = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
    conn.row_factory = sqlite3.Row
    return conn

# Criar tabela de livros
def create_table():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            title           TEXT    NOT NULL,
            author          TEXT    NOT NULL,
            published_at    DATE    NOT NULL,
            summary         TEXT
        )
    """)
    conn.commit()
    conn.close()