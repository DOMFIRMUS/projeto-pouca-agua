import sqlite3
import time

def setup_db(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS culturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL,
            kc_inicial REAL,
            kc_media REAL,
            kc_final REAL,
            data_plantio TEXT,
            dias_fase_inicial INTEGER,
            dias_meia_estacao INTEGER,
            dias_fase_final INTEGER,
            min_ce REAL,
            max_ce REAL
        )
    ''')
    conn.commit()
    return conn, cursor

def test_n_plus_1(conn, cursor, culturas):
    start_time = time.time()
    for cultura in culturas:
        cursor.execute("""
            INSERT INTO culturas (nome, kc_inicial, kc_media, kc_final, data_plantio, dias_fase_inicial, dias_meia_estacao, dias_fase_final, min_ce, max_ce)
            SELECT ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            WHERE NOT EXISTS (SELECT 1 FROM culturas WHERE nome = ?)
        """, cultura + (cultura[0],))
    conn.commit()
    return time.time() - start_time

def test_executemany(conn, cursor, culturas):
    start_time = time.time()
    cursor.executemany("""
        INSERT OR IGNORE INTO culturas (nome, kc_inicial, kc_media, kc_final, data_plantio, dias_fase_inicial, dias_meia_estacao, dias_fase_final, min_ce, max_ce)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, culturas)
    conn.commit()
    return time.time() - start_time

def run_benchmark():
    culturas = [
        (f'Cultura_{i}', 0.40, 1.00, 0.75, '2023-09-01', 20, 50, 20, 0.4, 0.4)
        for i in range(10000)
    ]

    conn1, cursor1 = setup_db(':memory:')
    time_n1 = test_n_plus_1(conn1, cursor1, culturas)

    conn2, cursor2 = setup_db(':memory:')
    time_em = test_executemany(conn2, cursor2, culturas)

    print(f"N+1 Approach: {time_n1:.4f} seconds")
    print(f"Executemany : {time_em:.4f} seconds")
    print(f"Speedup: {time_n1 / time_em:.2f}x faster")

if __name__ == '__main__':
    run_benchmark()
