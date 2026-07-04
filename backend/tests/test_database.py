import pytest
import sqlite3
import os
import tempfile

import backend.database as db
from backend.database import obter_projeto_por_codigo

@pytest.fixture
def temp_db():
    fd, path = tempfile.mkstemp()
    old_db_path = db.DB_PATH
    db.DB_PATH = path
    db.DATABASE_PATH = path

    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projetos_metadados (
            codigo_projeto TEXT PRIMARY KEY,
            nome_projeto TEXT,
            area_total_irrigada REAL
        )
    """)
    conn.commit()
    conn.close()

    yield path

    os.close(fd)
    os.remove(path)
    db.DB_PATH = old_db_path
    db.DATABASE_PATH = old_db_path

def test_obter_projeto_por_codigo_existing(temp_db):
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO projetos_metadados (codigo_projeto, nome_projeto, area_total_irrigada) VALUES (?, ?, ?)",
        ("TEST-1", "Projeto Teste", 10.5)
    )
    conn.commit()
    conn.close()

    resultado = obter_projeto_por_codigo("TEST-1")

    assert resultado is not None
    assert resultado["codigo_projeto"] == "TEST-1"
    assert resultado["nome_projeto"] == "Projeto Teste"
    assert resultado["area_total_irrigada"] == 10.5

def test_obter_projeto_por_codigo_non_existing(temp_db):
    resultado = obter_projeto_por_codigo("NON-EXISTING")
    assert resultado is None
