# -*- coding: utf-8 -*-
import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'pouca_agua.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historico_leitura (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT,
            umidade REAL NOT NULL DEFAULT 0.0,
            temperatura_max REAL NOT NULL,
            temperatura_min REAL NOT NULL,
            t_max REAL,
            t_min REAL,
            ur_media REAL,
            n_insolacao REAL,
            metodo_eto TEXT,
            status_solo TEXT NOT NULL DEFAULT 'Pendente',
            tempo_irrigacao_calculado REAL DEFAULT 0.0,
            eto_calculada REAL DEFAULT 0.0,
            cad_calculada REAL DEFAULT 0.0,
            irn_calculada REAL DEFAULT 0.0,
            comprimento_lateral_m REAL DEFAULT 0.0,
            perda_carga_total_mca REAL DEFAULT 0.0,
            data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projetos_metadados (
            codigo_projeto TEXT PRIMARY KEY,
            nome TEXT,
            nome_projeto TEXT,
            nome_propriedade TEXT,
            nome_proprietario TEXT,
            nome_projetista TEXT,
            codigo_subunidade TEXT,
            area_total_irrigada REAL,
            area_subunidade REAL,
            data_elaboracao TEXT,
            cultura TEXT,
            largura REAL,
            altura REAL,
            profundidade REAL,
            tipo_calculo_ps TEXT,
            ss_largura_faixa REAL,
            dco_diametro_copa REAL,
            ps_calculado REAL,
            tipo_disposicao TEXT,
            configuracao_linha TEXT,
            parametro_alpha REAL,
            condutividade_ko REAL,
            profundidade_z REAL,
            rw_calculado REAL,
            dw_calculado REAL,
            pw_final REAL,
            theta_cc REAL,
            theta_pmp REAL,
            fator_f REAL,
            cad_calculado REAL,
            irn_final REAL,
            turno_rega_final REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projeto_perdas_conexoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_projeto TEXT NOT NULL,
            v_d REAL,
            d_d REAL,
            a_p REAL,
            hfl_d REAL,
            d_c REAL,
            l_c REAL,
            v_c REAL,
            v_l REAL,
            hfl_l REAL,
            vilaca_limites_status INTEGER CHECK(vilaca_limites_status IN (0, 1)),
            data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (codigo_projeto) REFERENCES projetos_metadados(codigo_projeto)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projeto_sistema_irrigacao (
            codigo_projeto TEXT PRIMARY KEY,
            espacamento_fileiras_sr REAL,
            espacamento_plantas_sp REAL,
            diametro_molhado_dw REAL,
            num_gotejadores_np INTEGER,
            pw_calculado REAL,
            FOREIGN KEY (codigo_projeto) REFERENCES projetos_metadados(codigo_projeto)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projeto_hidraulica_lateral (
            codigo_projeto TEXT PRIMARY KEY,
            pressao_h REAL,
            h_var_fraction REAL,
            declividade_so REAL,
            k_linha REAL,
            l_estimado REAL,
            razo_ponto_minimo_ell_l REAL,
            lmax_perfil_ii_a REAL,
            lmax_perfil_ii_b REAL,
            lmax_perfil_ii_c REAL,
            perfil_pressao_tipo TEXT,
            perfil_pressao_final TEXT,
            lmax_final_calculado REAL,
            denominador_seguro_status INTEGER,
            se_vazao REAL,
            q_media REAL,
            data_calculo TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (codigo_projeto) REFERENCES projetos_metadados(codigo_projeto)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projeto_hidraulica_derivacao (
            codigo_projeto TEXT PRIMARY KEY,
            declividade_derivacao REAL,
            pressao_entrada_h REAL,
            comprimento_total_l REAL,
            vazao_ql REAL,
            espacamento_sl REAL,
            distancia_sl1 REAL,
            variacao_hvar REAL,
            estrategia_dimensionamento TEXT,
            zitterell_faixa_status INTEGER,
            FOREIGN KEY (codigo_projeto) REFERENCES projetos_metadados(codigo_projeto)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS culturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL,
            kc_inicial REAL,
            kc_meio REAL,
            kc_final REAL,
            dias_fase_inicial INTEGER,
            dias_meia_estacao INTEGER,
            dias_fase_final INTEGER,
            min_ce REAL,
            max_ce REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bancos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT UNIQUE NOT NULL,
            taxa_mensal REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def salvar_dados_solo_p58(codigo_projeto, f, pe, tipo, cad, irn):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE projetos_metadados
        SET fator_f = ?,
            cad_calculado = ?,
            irn_final = ?
        WHERE codigo_projeto = ?
    """, (f, cad, irn, codigo_projeto))
    conn.commit()
    conn.close()

def salvar_dados_area_sombreada(codigo_projeto, dados):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if we need to insert or update (upsert simulation)
    cursor.execute("SELECT 1 FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO projetos_metadados (codigo_projeto) VALUES (?)", (codigo_projeto,))

    cursor.execute("""
        UPDATE projetos_metadados
        SET largura = ?,
            altura = ?,
            profundidade = ?,
            tipo_calculo_ps = ?,
            ss_largura_faixa = ?,
            dco_diametro_copa = ?,
            ps_calculado = ?
        WHERE codigo_projeto = ?
    """, (
        dados.get("largura", 0.0),
        dados.get("altura", 0.0),
        dados.get("profundidade", 0.0),
        dados.get("tipo_calculo_ps", ""),
        dados.get("ss_largura_faixa", 0.0),
        dados.get("dco_diametro_copa", 0.0),
        dados.get("ps_calculado", 0.0),
        codigo_projeto
    ))
    conn.commit()
    conn.close()
    return True

def salvar_dados_area_umedecida(codigo_projeto, dados):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO projetos_metadados (codigo_projeto) VALUES (?)", (codigo_projeto,))

    cursor.execute("""
        UPDATE projetos_metadados
        SET tipo_disposicao = ?,
            configuracao_linha = ?,
            parametro_alpha = ?,
            condutividade_ko = ?,
            profundidade_z = ?,
            rw_calculado = ?,
            dw_calculado = ?,
            pw_final = ?
        WHERE codigo_projeto = ?
    """, (
        dados.get("tipo_disposicao", ""),
        dados.get("configuracao_linha", ""),
        dados.get("parametro_alpha", 0.0),
        dados.get("condutividade_ko", 0.0),
        dados.get("profundidade_z", 0.0),
        dados.get("rw_calculado", 0.0),
        dados.get("dw_calculado", 0.0),
        dados.get("pw_final", 0.0),
        codigo_projeto
    ))
    conn.commit()
    conn.close()
    return True

def salvar_projeto_hidraulica_lateral(codigo_projeto, pressao_h, h_var_fraction, declividade_so, k_linha, l_estimado, razo_ponto, lmax_iia, lmax_iib, perfil_tipo):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO projeto_hidraulica_lateral (
                codigo_projeto, pressao_h, h_var_fraction, declividade_so, k_linha, l_estimado, razo_ponto_minimo_ell_l, lmax_perfil_ii_a, lmax_perfil_ii_b, perfil_pressao_tipo
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(codigo_projeto) DO UPDATE SET
                pressao_h=excluded.pressao_h,
                h_var_fraction=excluded.h_var_fraction,
                declividade_so=excluded.declividade_so,
                k_linha=excluded.k_linha,
                l_estimado=excluded.l_estimado,
                razo_ponto_minimo_ell_l=excluded.razo_ponto_minimo_ell_l,
                lmax_perfil_ii_a=excluded.lmax_perfil_ii_a,
                lmax_perfil_ii_b=excluded.lmax_perfil_ii_b,
                perfil_pressao_tipo=excluded.perfil_pressao_tipo
        """, (codigo_projeto, pressao_h, h_var_fraction, declividade_so, k_linha, l_estimado, razo_ponto, lmax_iia, lmax_iib, perfil_tipo))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error saving: {e}")
        return False
    finally:
        conn.close()

def salvar_dados_solo_irn(codigo_projeto, theta_cc, theta_pmp, fator_f, cad_calculado, irn_final, turno_rega_final):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        return False

    try:
        cursor.execute("""
            UPDATE projetos_metadados
            SET theta_cc = ?,
                theta_pmp = ?,
                fator_f = ?,
                cad_calculado = ?,
                irn_final = ?,
                turno_rega_final = ?
            WHERE codigo_projeto = ?
        """, (theta_cc, theta_pmp, fator_f, cad_calculado, irn_final, turno_rega_final, codigo_projeto))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error in salvar_dados_solo_irn: {e}")
        return False
    finally:
        conn.close()

def salvar_hidraulica_derivacao(codigo_projeto, declividade_derivacao, pressao_entrada_h,
                               comprimento_total_l, vazao_ql, espacamento_sl, distancia_sl1,
                               variacao_hvar, estrategia_dimensionamento, zitterell_faixa_status):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO projeto_hidraulica_derivacao (
                codigo_projeto, declividade_derivacao, pressao_entrada_h, comprimento_total_l,
                vazao_ql, espacamento_sl, distancia_sl1, variacao_hvar, estrategia_dimensionamento,
                zitterell_faixa_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(codigo_projeto) DO UPDATE SET
                declividade_derivacao=excluded.declividade_derivacao,
                pressao_entrada_h=excluded.pressao_entrada_h,
                comprimento_total_l=excluded.comprimento_total_l,
                vazao_ql=excluded.vazao_ql,
                espacamento_sl=excluded.espacamento_sl,
                distancia_sl1=excluded.distancia_sl1,
                variacao_hvar=excluded.variacao_hvar,
                estrategia_dimensionamento=excluded.estrategia_dimensionamento,
                zitterell_faixa_status=excluded.zitterell_faixa_status
        """, (
            codigo_projeto, declividade_derivacao, pressao_entrada_h, comprimento_total_l,
            vazao_ql, espacamento_sl, distancia_sl1, variacao_hvar, estrategia_dimensionamento,
            zitterell_faixa_status
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error in salvar_hidraulica_derivacao: {e}")
        return False
    finally:
        conn.close()

def salvar_perdas_conexoes(codigo_projeto, v_d, d_d, a_p, hfl_d, d_c, l_c, v_c, v_l, hfl_l, limites_status):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO projeto_perdas_conexoes
            (codigo_projeto, v_d, d_d, a_p, hfl_d, d_c, l_c, v_c, v_l, hfl_l, vilaca_limites_status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (codigo_projeto, v_d, d_d, a_p, hfl_d, d_c, l_c, v_c, v_l, hfl_l, limites_status))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Error in salvar_perdas_conexoes: {e}")
        return False
    finally:
        conn.close()

def insert_projeto_hidraulica_lateral(codigo_projeto, k_linha, se_vazao, q_media, lmax_perfil_ii_c, perfil_pressao_tipo):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO projeto_hidraulica_lateral (
                codigo_projeto, k_linha, se_vazao, q_media, lmax_perfil_ii_c, perfil_pressao_tipo
            ) VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(codigo_projeto) DO UPDATE SET
                k_linha=excluded.k_linha,
                se_vazao=excluded.se_vazao,
                q_media=excluded.q_media,
                lmax_perfil_ii_c=excluded.lmax_perfil_ii_c,
                perfil_pressao_tipo=excluded.perfil_pressao_tipo,
                data_calculo=CURRENT_TIMESTAMP
        """, (codigo_projeto, k_linha, se_vazao, q_media, lmax_perfil_ii_c, perfil_pressao_tipo))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error in insert_projeto_hidraulica_lateral: {e}")
        return False
    finally:
        conn.close()

def salvar_hidraulica_lateral(codigo_projeto, perfil_pressao, lmax, status):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO projeto_hidraulica_lateral (codigo_projeto, perfil_pressao_final, lmax_final_calculado, denominador_seguro_status)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(codigo_projeto) DO UPDATE SET
                perfil_pressao_final = excluded.perfil_pressao_final,
                lmax_final_calculado = excluded.lmax_final_calculado,
                denominador_seguro_status = excluded.denominador_seguro_status
        """, (codigo_projeto, perfil_pressao, lmax, status))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Database error in salvar_hidraulica_lateral: {e}")
        return False
    finally:
        conn.close()

def obter_hidraulica_lateral(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projeto_hidraulica_lateral WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None

def get_projeto_hidraulica_lateral(codigo_projeto):
    return obter_hidraulica_lateral(codigo_projeto)

def get_bancos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bancos")
    bancos = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return bancos

def insert_banco(nome, taxa):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO bancos (nome, taxa_mensal) VALUES (?, ?)", (nome, taxa))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def delete_banco(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM bancos WHERE id = ?", (id,))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()


def obter_projeto_por_codigo(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None

def obter_resumo_hidraulico(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projeto_hidraulica_lateral WHERE codigo_projeto = ?", (codigo_projeto,))
    lateral = cursor.fetchone()
    cursor.execute("SELECT * FROM projeto_hidraulica_derivacao WHERE codigo_projeto = ?", (codigo_projeto,))
    derivacao = cursor.fetchone()
    conn.close()
    return {"lateral": dict(lateral) if lateral else None, "derivacao": dict(derivacao) if derivacao else None}
def insert_leitura(*args, **kwargs): pass
def get_ultima_leitura(*args, **kwargs): return None
def update_leitura_status(*args, **kwargs): pass
def get_historico(*args, **kwargs): return []
def seed_culturas(*args, **kwargs): pass
def get_culturas(*args, **kwargs): return []
def insert_projeto(*args, **kwargs): pass
def get_projeto_metadados(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def vincular_cultura_projeto(*args, **kwargs): pass
def get_projeto_sistema_irrigacao(codigo_projeto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projeto_sistema_irrigacao WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None
def calcular_e_salvar_irn(*args, **kwargs): pass
def calcular_e_salvar_perdas_conexoes(*args, **kwargs): pass
def obter_projeto(*args, **kwargs): pass
def insert_projeto_metadados(*args, **kwargs): pass

def update_area_umedecida_projeto(*args, **kwargs): pass
def insert_projeto_sistema_irrigacao(*args, **kwargs): pass
def get_projeto_hidraulica_derivacao(*args, **kwargs): pass

def update_area_sombreada_projeto(*args, **kwargs): pass
def get_cultura_por_nome(*args, **kwargs): return None
