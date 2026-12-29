import os
import sqlite3

def get_connection():
    """Retorna uma conexão SQLite pronta para uso com acesso por nome de coluna."""
    db_path = os.getenv("DATABASE_PATH", os.path.join("instance", "app.db"))
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn
