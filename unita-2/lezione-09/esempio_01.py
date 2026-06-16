# pdf_automation.py
"""
Pipeline: PDF → Extract → Classify → Database.
Pattern riutilizzabile per qualsiasi tipo di documento.
"""

import os
from pathlib import Path
import json
import logging
import PyPDF2
from openai import OpenAI
import sqlite3
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

client = OpenAI()
DB_PATH = "documents.db"

def extract_text(pdf_path):
    """Estrae testo da PDF."""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
    logger.info(f"Estratti {len(text)} caratteri da {pdf_path}")
    return text

def classify_document(text):
    """Classifica il documento usando LLM."""
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "Classifica il documento: invoice, contract, "
                    "report, other. Rispondi SOLO con la categoria."
                )
            },
            {"role": "user", "content": text[:2000]}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()

def init_db():
    conn = sqlite3.connect(DB_PATH)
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

def save_to_db(filename, category, text):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO documents "
        "(filename, category, text_preview, processed_at) "
        "VALUES (?, ?, ?, ?)",
        (filename, category, text[:500], datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def process_folder(folder_path):
    """Processa tutti i PDF in una cartella."""
    folder = Path(folder_path)
    init_db()
    processed = 0
    errors = 0

    for pdf_file in folder.glob("*.pdf"):
        try:
            logger.info(f"Processing: {pdf_file.name}")
            text = extract_text(pdf_file)

            if not text.strip():
                logger.warning(f"Nessun testo in {pdf_file.name}")
                continue

            category = classify_document(text)
            save_to_db(pdf_file.name, category, text)
            logger.info(f"{pdf_file.name} → {category}")
            processed += 1

        except Exception as e:
            logger.error(f"Errore su {pdf_file.name}: {e}")
            errors += 1

    logger.info(f"Completato: {processed} processati, {errors} errori")

if __name__ == "__main__":
    process_folder("./documents")
