import sqlite3

DB_PATH = 'pouca_agua.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projetos_metadados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT UNIQUE NOT NULL,
            nome_projeto TEXT NOT NULL,
            area_total_irrigada REAL,
            cultura_id INTEGER,
            estagio_selecionado TEXT
        )
    ''')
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
            dias_fase_final INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def seed_culturas():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO culturas (nome, kc_inicial, kc_media, kc_final, dias_fase_inicial, dias_meia_estacao, dias_fase_final) VALUES ('Tomate', 0.6, 1.15, 0.8, 30, 40, 30)")
    conn.commit()
    conn.close()
