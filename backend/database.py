
import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), 'pouca_agua.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS culturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            kc_inicial REAL NOT NULL,
            kc_medio REAL NOT NULL,
            kc_final REAL NOT NULL,
            dias_fase_inicial INTEGER NOT NULL,
            dias_meia_estacao INTEGER NOT NULL,
            dias_fase_final INTEGER NOT NULL,
            min_ce REAL,
            max_ce REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projetos_metadados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT UNIQUE NOT NULL,
            nome_projeto TEXT,
            largura INTEGER,
            altura INTEGER,
            profundidade INTEGER,
            tipo_calculo_ps TEXT,
            ss_largura_faixa REAL,
            dco_diametro_copa REAL,
            ps_calculado REAL,
            cultura_id INTEGER,
            estagio_selecionado TEXT CHECK(estagio_selecionado IN ('inicial', 'meia_estacao', 'final')),
            tipo_disposicao TEXT,
            configuracao_linha TEXT,
            parametro_alpha REAL,
            condutividade_ko REAL,
            profundidade_z REAL,
            tipo_calculo TEXT,
            dw_diametro_molhado REAL,
            pw_area_umedecida REAL,
            ps_area_sombreada REAL,
            fator_f REAL,
            precipitacao_efetiva REAL,
            tipo_irrigacao TEXT,
            cad_calculado REAL,
            irn_calculada REAL,
            rw_calculado REAL,
            dw_calculado REAL,
            pw_final REAL,
            q_vazao REAL,
            espacamento_plantas_m REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projeto_hidraulica_lateral (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT UNIQUE NOT NULL,
            k_linha_coeficiente REAL,
            lmax_iterativo REAL,
            solver_convergiu INTEGER,
            perfil_pressao_tipo TEXT,
            FOREIGN KEY (codigo_projeto) REFERENCES projetos_metadados(codigo_projeto)
        )
    ''')
    conn.commit()
    conn.close()

def get_projeto_metadados(codigo_projeto):
    pass

def obter_projeto_por_codigo(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM projetos_metadados WHERE codigo_projeto = ?', (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def insert_projeto(dados):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''INSERT INTO projetos_metadados (codigo_projeto) VALUES (?)''', (dados.get("codigo_projeto"),))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def salvar_hidraulica_lateral(codigo_projeto, k_linha, lmax, convergiu, perfil):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Try inserting the lateral table first, if it fails then update it.
    cursor.execute('''
        INSERT INTO projeto_hidraulica_lateral (codigo_projeto, k_linha_coeficiente, lmax_iterativo, solver_convergiu, perfil_pressao_tipo)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(codigo_projeto) DO UPDATE SET
            k_linha_coeficiente=excluded.k_linha_coeficiente,
            lmax_iterativo=excluded.lmax_iterativo,
            solver_convergiu=excluded.solver_convergiu,
            perfil_pressao_tipo=excluded.perfil_pressao_tipo
    ''', (codigo_projeto, k_linha, lmax, convergiu, perfil))
    conn.commit()
    conn.close()

def salvar_dados_solo_p58(*args, **kwargs):
    pass

def insert_leitura(*args, **kwargs):
    pass

def get_ultima_leitura(*args, **kwargs):
    return {"temperatura_max": 30.0, "temperatura_min": 20.0, "umidade": 50.0}

def update_leitura_status(*args, **kwargs):
    pass

def get_historico(*args, **kwargs):
    return []

def seed_culturas(*args, **kwargs):
    pass

def get_culturas(*args, **kwargs):
    return []

def get_bancos(*args, **kwargs):
    return []

def insert_banco(*args, **kwargs):
    pass

def delete_banco(*args, **kwargs):
    pass

def obter_resumo_hidraulico(*args, **kwargs):
    return {}
def insert_projeto_metadados(*args, **kwargs):
    pass
