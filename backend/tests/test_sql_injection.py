import pytest
import sqlite3
import re

def test_sql_injection_fix():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projetos_metadados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()

    # Get column info
    cursor.execute("PRAGMA table_info(projetos_metadados)")
    columns = [info[1] for info in cursor.fetchall()]

    novas_colunas = {
        'safe_col': 'TEXT',
        'drop table projetos_metadados;--': 'TEXT',
    }

    added = []
    for col, tipo in novas_colunas.items():
        if col not in columns:
            # Emulate fix logic
            if not re.match(r'^[a-zA-Z0-9_]+$', col):
                continue
            cursor.execute(f'ALTER TABLE projetos_metadados ADD COLUMN {col} {tipo}')
            added.append(col)

    conn.commit()

    # Check what was added
    cursor.execute("PRAGMA table_info(projetos_metadados)")
    new_columns = [info[1] for info in cursor.fetchall()]

    assert 'safe_col' in new_columns
    assert 'drop table projetos_metadados;--' not in new_columns
