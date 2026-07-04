import sqlite3
import time
import os

def setup_db(db_name):
    if os.path.exists(db_name):
        os.remove(db_name)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE projetos_metadados (id INTEGER PRIMARY KEY, old_col1 TEXT, old_col2 TEXT)")

    # insert 10,000 rows
    cursor.execute("BEGIN TRANSACTION")
    for i in range(10000):
        cursor.execute("INSERT INTO projetos_metadados (old_col1, old_col2) VALUES ('test', 'data')")
    conn.commit()
    conn.close()

def bench_n1():
    setup_db('test1.db')
    conn = sqlite3.connect('test1.db')
    cursor = conn.cursor()

    novas_colunas = {f'col_{i}': 'TEXT' for i in range(20)}
    cursor.execute("PRAGMA table_info(projetos_metadados)")
    columns = [info[1] for info in cursor.fetchall()]

    start = time.time()
    for col_name, col_type in novas_colunas.items():
        if col_name not in columns:
            cursor.execute(f"ALTER TABLE projetos_metadados ADD COLUMN {col_name} {col_type}")
    conn.commit()
    end = time.time()
    conn.close()
    return end - start

def bench_recreate():
    setup_db('test2.db')
    conn = sqlite3.connect('test2.db')
    cursor = conn.cursor()

    novas_colunas = {f'col_{i}': 'TEXT' for i in range(20)}
    cursor.execute("PRAGMA table_info(projetos_metadados)")
    columns = [info[1] for info in cursor.fetchall()]

    start = time.time()
    cols_to_add = {k: v for k, v in novas_colunas.items() if k not in columns}

    if cols_to_add:
        # get all columns
        all_cols = columns + list(cols_to_add.keys())

        # we don't have schema for old columns, which is a major problem with recreation!
        # wait, we can just get the sql from sqlite_master!
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='projetos_metadados'")
        old_sql = cursor.fetchone()[0]

        # doing recreation correctly is VERY complex because of constraints, foreign keys, etc.
        pass

    end = time.time()
    conn.close()
    return end - start

print(f"N+1 time (10k rows): {bench_n1():.5f}s")
