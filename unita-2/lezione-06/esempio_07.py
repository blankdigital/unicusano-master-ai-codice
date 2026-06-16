import sqlite3
from datetime import datetime

def init_db(db_path="documents.db"):
    """Crea la tabella se non esiste."""
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            category TEXT NOT NULL,
            text_preview TEXT,
            processed_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_to_db(filename, category, text, db_path="documents.db"):
    """Salva il risultato nel database."""
    conn = sqlite3.connect(db_path)
    conn.execute(
        "INSERT INTO documents (filename, category, text_preview, processed_at) "
        "VALUES (?, ?, ?, ?)",
        (filename, category, text[:500], datetime.now().isoformat())
    )
    conn.commit()
    conn.close()
