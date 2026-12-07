import sqlite3
from pathlib import Path
from contextlib import contextmanager

@contextmanager
def db(path):
    conn=sqlite3.connect(path)
    conn.row_factory=sqlite3.Row
    try:
        with conn: yield conn
    finally: conn.close()

def init_db(path):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    with db(path) as c:
        c.execute('''CREATE TABLE IF NOT EXISTS produtos(id INTEGER PRIMARY KEY, nome TEXT NOT NULL, categoria TEXT NOT NULL, quantidade REAL NOT NULL CHECK(quantidade>=0), unidade TEXT NOT NULL, estoque_minimo REAL NOT NULL CHECK(estoque_minimo>=0), criado_em TEXT DEFAULT CURRENT_TIMESTAMP)''')
