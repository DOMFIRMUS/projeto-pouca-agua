import sqlite3
import time
import os

def setup_db(db_name):
    if os.path.exists(db_name):
        os.remove(db_name)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE projetos_metadados (id INTEGER PRIMARY KEY, old_col1 TEXT, old_col2 TEXT)")
    conn.commit()
    conn.close()

def bench_n1():
    setup_db('test1.db')
    conn = sqlite3.connect('test1.db')
    cursor = conn.cursor()
    novas_colunas = {f'col_{i}': 'TEXT' for i in range(20)}
    start = time.time()
    for col_name, col_type in novas_colunas.items():
        cursor.execute(f"ALTER TABLE projetos_metadados ADD COLUMN {col_name} {col_type}")
    conn.commit()
    end = time.time()
    conn.close()
    return end - start

def bench_n1_tx():
    setup_db('test2.db')
    conn = sqlite3.connect('test2.db')
    cursor = conn.cursor()
    novas_colunas = {f'col_{i}': 'TEXT' for i in range(20)}
    start = time.time()
    # explicitly start a transaction, though we might already be in one
    cursor.execute("BEGIN TRANSACTION")
    for col_name, col_type in novas_colunas.items():
        cursor.execute(f"ALTER TABLE projetos_metadados ADD COLUMN {col_name} {col_type}")
    conn.commit()
    end = time.time()
    conn.close()
    return end - start

n1 = bench_n1()
tx = bench_n1_tx()
print(f"N+1 time (default isolation): {n1:.5f}s")
print(f"N+1 time (explicit tx): {tx:.5f}s")
