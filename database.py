import sqlite3

conn = sqlite3.connect("stockflow.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes(
        id INTEGER PRIMARY KEY,
        nome TEXT,
        email TEXT,
        cidade TEXT
    )
    """)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY,
        nome TEXT,
        preco REAL,
        categoria TEXT,
        quantidade INTEGER
    )
    """)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas(
        id INTEGER PRIMARY KEY,
        cliente_id INTEGER,
        produto_id INTEGER,
        quantidade INTEGER,
        data_venda TEXT,
        FOREIGN KEY (cliente_id) REFERENCES clientes(id),
        FOREIGN KEY (produto_id) REFERENCES produtos(id)
    )
    """)

conn.commit()
conn.close()

def conectar():
    conn = sqlite3.connect("stockflow.db")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn