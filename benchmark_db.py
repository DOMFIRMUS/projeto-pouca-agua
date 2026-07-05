import time
import sqlite3
import os

from backend.database import salvar_dados_area_umedecida, init_db, get_db_connection

def setup():
    if os.path.exists("irrigacao.db"):
        os.remove("irrigacao.db")
    init_db()

    # insert dummy project
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("INSERT INTO projetos_metadados (codigo_projeto) VALUES ('PROJ-1')")
    c.execute("INSERT INTO historico_leitura (codigo_projeto) VALUES ('PROJ-1')")
    conn.commit()
    conn.close()

def run_benchmark(n):
    start = time.time()
    for _ in range(n):
        salvar_dados_area_umedecida('PROJ-1', {
            'tipo_disposicao': 'teste',
            'configuracao_linha': 'teste',
            'parametro_alpha': 1.0,
            'condutividade_ko': 1.0,
            'profundidade_z': 1.0,
            'rw_calculado': 1.0,
            'dw_calculado': 1.0,
            'pw_final': 1.0
        })
    end = time.time()
    print(f"Time for {n} iterations: {end - start:.4f} seconds")

setup()
run_benchmark(100)
