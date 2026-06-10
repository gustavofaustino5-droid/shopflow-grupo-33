import sqlite3

def get_connection():
    conn = sqlite3.connect("pedido.db")
    return conn

def criar_tabelas():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pedidos (
        pedido_id TEXT PRIMARY KEY,
        correlation_id TEXT NOT NULL,
        status TEXT NOT NULL,
        pagamento_ok BOOLEAN,
        fraude_ok BOOLEAN,
        criado_em TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS eventos_processados (
        evento_id TEXT PRIMARY KEY,
        processado_em TEXT
    )
    """)

    conn.commit()
    conn.close()
    
