# backend/app.py
# -*- coding: utf-8 -*-
import math
# backend/app.py
import os
import sqlite3
import json
from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
from backend.database import obter_projeto_por_codigo, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, get_culturas, insert_projeto, get_projeto_metadados, seed_culturas

from backend.models.irrigacao import CalculadorIrrigacao
from backend.models.irrigacao import CalculadorIrrigacao

app = Flask(__name__)
CORS(app)

@app.route('/api/projetos/<string:codigo_projeto>/linha-lateral-declive', methods=['POST'])
def linha_lateral_declive_endpoint(codigo_projeto):
    projeto = obter_projeto_por_codigo(codigo_projeto)
    if not projeto:
        return jsonify({"erro": "Projeto inexistente."}), 404

import datetime

app = Flask(__name__)
CORS(app)

calculador = CalculadorIrrigacao()

# Inicializa o banco de dados




from backend.models.irrigacao import CalculadorIrrigacao
from backend.models.irrigacao import CalculadorIrrigacao
import datetime






from backend.database import obter_projeto_por_codigo, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_bancos, insert_banco, delete_banco
from backend.database import obter_projeto_por_codigo, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, insert_projeto, get_projeto_metadados, get_bancos, insert_banco, delete_banco
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, get_bancos, insert_banco, delete_banco, insert_projeto
from backend.database import obter_projeto_por_codigo, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, insert_projeto
from backend.database import init_db, obter_projeto_por_codigo, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_bancos, insert_banco, delete_banco
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, insert_projeto

app = Flask(__name__)
init_db()
seed_culturas()

# Variáveis do sistema para cálculos
dados_sistema = {
    "mes_atual": 10,                # Outubro (mês crítico de calor)
    "solo_cc": 0.27,                # Capacidade de campo m³/m³ (ex: solo argiloso)
    "solo_pmp": 0.14,               # Ponto de murcha permanente m³/m³
    "profundidade_raiz_m": 0.40,    # Raiz do cultivo atual (0.4 metros)
    "fator_deplecao_f": 0.50,       # Fator f da tabela 6 da tese
    "porcentagem_umedecida_pw": 50.0, # Gotejamento cobre 50% da área
    "espacamento_plantas_sp": 0.5,
    "espacamento_fileiras_sr": 1.0,
    "dw_diametro_molhado": 0.3,
    "vazao_emissor_qa": 2.0,
    "espacamento_plantas_m": 0.5,   # Espaçamento entre plantas na fileira
    "espacamento_fileiras_m": 1.0,   # Espaçamento entre fileiras
    "espacamento_fileiras_m": 1.0,  # Espaçamento entre fileiras
    "ce_solo_min": 1.0,             # Condutividade elétrica mínima do solo suportada (dS/m) - padrão
    "ce_solo_max": 3.0,             # Condutividade elétrica máxima tolerada pela cultura (dS/m)
    "uniformidade_emissao_decimal": 0.90 # Uniformidade de emissão do gotejador (90%)
}

@app.route('/api/status', methods=['GET'])
def obter_status():
    ultima_leitura = get_ultima_leitura()

    if not ultima_leitura:
        return jsonify({"erro": "Nenhuma leitura encontrada no banco de dados."}), 404

    temperatura_max = ultima_leitura['temperatura_max']
    temperatura_min = ultima_leitura['temperatura_min']
    umidade_atual = ultima_leitura['umidade']
    leitura_id = ultima_leitura['id']

    culturas = get_culturas()
    kc_atual = 1.0 # Default fallback
    dados_sistema["ce_solo_min"] = dados_sistema["ce_solo_min"]
    dados_sistema["ce_solo_max"] = dados_sistema["ce_solo_max"]

    if culturas:
        cultura_ativa = culturas[0]
        dados_sistema["ce_solo_min"] = cultura_ativa.get('dados_sistema["ce_solo_min"]', dados_sistema["ce_solo_min"])
        dados_sistema["ce_solo_max"] = cultura_ativa.get('dados_sistema["ce_solo_max"]', dados_sistema["ce_solo_max"])
        kc_atual = calculador.obter_kc_atual(
            data_plantio=cultura_ativa['data_plantio'],
            dias_fases={
                'inicial': cultura_ativa['dias_fase_inicial'],
                'meia_estacao': cultura_ativa['dias_meia_estacao'],
                'final': cultura_ativa['dias_fase_final']
            },
            kc_valores={
                'inicial': cultura_ativa['kc_inicial'],
                'media': cultura_ativa['kc_media'],
                'final': cultura_ativa['kc_final']
            }
        )

    # Calculates everything using the last defined _calcular_engenharia
    metodo_eto = request.args.get('metodo_eto', 'hargreaves')
    ce_agua_ds_m = request.args.get('ce_agua_ds_m', default=0.5, type=float)
    calc = _calcular_engenharia(temperatura_max, temperatura_min, umidade_atual, ce_agua_ds_m, metodo_eto)

    status_resposta = {
        "id": leitura_id,
        "umidade": umidade_atual,
        "temperatura_max": temperatura_max,
        "temperatura_min": temperatura_min,
        "status": "Não Irrigar",
        "acao": "Manter",
        "mensagem_acao": "Solo úmido o suficiente.",
        "kc_atual": kc_atual,
        "metricas_tese": calc
    }

    if calc.get("irn_max", 0) > 0 and umidade_atual < 50:
        status_resposta["status"] = "Irrigar"
        status_resposta["acao"] = "Ligar"
        status_resposta["mensagem_acao"] = "Irrigação Necessária."

    update_leitura_status(leitura_id, status_resposta["status"])

    return jsonify(status_resposta), 200


def _calcular_engenharia(temperatura_max, temperatura_min, umidade_atual, ce_agua_ds_m, metodo_eto='hargreaves', codigo_projeto=None):
    t_media = (temperatura_max + temperatura_min) / 2

    if metodo_eto.lower() == 'blaney-criddle':
        eto = calculador.calcular_eto_blaney_criddle(
            t_media,
            mes_index=dados_sistema["mes_atual"],
            latitude_sul=-22.0
        )
    elif metodo_eto.lower() == 'penman-monteith':
        # Penman-Monteith required inputs, using defaults for robustness if not passed
        rn = float(request.args.get('rn', 15.0))
        g = float(request.args.get('g', 0.0))
        u2 = float(request.args.get('u2', 2.0))
        delta = float(request.args.get('delta', 0.15))
        gama = float(request.args.get('gama', 0.066))

        # Integração da Sub-rotina Hidráulica de Pressões e Déficit de Pressão de Vapor
        es_calculado = calculador.calcular_pressao_saturacao_es(temperatura_max, temperatura_min)
        ea_calculado = calculador.calcular_pressao_atual_ea(es_calculado, umidade_atual)
        deficit_vapor = calculador.calcular_deficit_vapor(es_calculado, ea_calculado)

        eto = calculador.calcular_eto_penman_monteith(
            rn, g, t_media, u2, es_calculado, ea_calculado, delta, gama
        )
        n_insolacao = request.args.get('n', default=8.0, type=float)
        ra = calculador.obter_radiacao_solar_ra(-22.0, dados_sistema["mes_atual"])
        N_max = calculador.obter_duracao_maxima_n(-22.0, dados_sistema["mes_atual"])
        rs = calculador.calcular_radiacao_solar_rs(ra, n_insolacao, N_max)
        rso, rns = calculador.calcular_rns(rs, ra, altitude_m=500.0)

        # We need `ea` here. It is fetched below. Let's just calculate it.
        ea = float(request.args.get('ea', 1.5))
        r_nl, rn_calc = calculador.calcular_rn(temperatura_max, temperatura_min, ea, rs, rso, rns)

        # Pass the calculated rn or allow override via args
        rn = request.args.get('rn', default=rn_calc, type=float)
        g = float(request.args.get('g', 0.0))
        u2 = float(request.args.get('u2', 2.0))
        es = float(request.args.get('es', 3.0))
        ea = float(request.args.get('ea', 1.5))
        delta = float(request.args.get('delta', 0.15))
        gama = float(request.args.get('gama', 0.066))

        eto = calculador.calcular_eto_penman_monteith(
            rn, g, t_media, u2, es, ea, delta, gama,
            mes_index=dados_sistema["mes_atual"]
        )
    else:
        eto = calculador.calcular_eto_hargreaves(
            temperatura_max,
            temperatura_min,
            latitude=-22.0,
            mes_index=dados_sistema["mes_atual"]
        )

    cad, irn_max = calculador.calcular_irn_e_cad(
        dados_sistema["solo_cc"],
        dados_sistema["solo_pmp"],
        dados_sistema["profundidade_raiz_m"],
        dados_sistema["fator_deplecao_f"],
        dados_sistema["porcentagem_umedecida_pw"],
        etc_calculada=eto
    )

    turno_rega_max_dias = calculador.calcular_turno_rega_max(
        irn_max_mm=irn_max,
        etc_mm_dia=eto,
        sp_m=dados_sistema["espacamento_plantas_m"],
        sr_m=dados_sistema["espacamento_fileiras_m"]
    )

    # Verifica se foi enviada a condutividade elétrica da água via query params
    ce_agua_ds_m = request.args.get('ce_agua_ds_m', default=0.5, type=float)

    fl, itn = calculador.calcular_itn(
        irn_max,
        ce_agua_ds_m,
        dados_sistema['ce_solo_min'],
        dados_sistema['ce_solo_max'],
        dados_sistema["uniformidade_emissao_decimal"]
    )

    analise = calculador.avaliar_status_solo(umidade_atual)

    if analise["irrigar"]:
        defice_proporcional = (dados_sistema["solo_cc"] - (umidade_atual/100 * dados_sistema["solo_cc"]))
        itn_mm = defice_proporcional * irn_max
        tempo_estimado_minutos = round((defice_proporcional * itn * 60) / max(eto, 1), 1)
    else:
        tempo_estimado_minutos = 0.0
        itn_mm = 0.0

    analise = calculador.avaliar_status_solo(umidade_atual)

    if analise["irrigar"]:
        defice_proporcional = (dados_sistema["solo_cc"] - (umidade_atual/100 * dados_sistema["solo_cc"]))
        itn_mm = defice_proporcional * irn_max
        tempo_estimado_minutos = round((defice_proporcional * itn * 60) / max(eto, 1), 1)
    else:
        tempo_estimado_minutos = 0.0
        itn_mm = 0.0

    ti_horas, np_emissores = calculador.calcular_tempo_irrigacao(
        itn_mm,
        dados_sistema["espacamento_plantas_sp"],
        dados_sistema["espacamento_fileiras_sr"],
        dados_sistema["porcentagem_umedecida_pw"],
        dados_sistema["dw_diametro_molhado"],
        dados_sistema["vazao_emissor_qa"]
    )

    tempo_irrigacao_calculado_minutos = max(tempo_estimado_minutos, 0.0)
    tempo_irrigacao_horas = tempo_irrigacao_calculado_minutos / 60.0
    agenda_rega = calculador.fracionar_tempo_irrigacao(tempo_irrigacao_horas)

    es_placeholder = 2.4
    ur_placeholder = 60.0
    ea_placeholder = calculador.calcular_pressao_atual_ea(es_placeholder, ur_placeholder)
    deficit_pressao_vapor_kpa = calculador.calcular_deficit_pressao_vapor(es_placeholder, ea_placeholder)

    try:
        comprimento_lateral_m = calculador.comprimento_trecho_a_trecho(
            diametro_m=dados_sistema.get("diametro_lateral_m", 0.016),
            vazao_emissor_m3s=dados_sistema["vazao_emissor_qa"] / 3600000.0,
            espacamento_m=dados_sistema["espacamento_plantas_m"],
            pressao_entrada_mca=dados_sistema.get("pressao_entrada_mca", 10.0),
            declividade=dados_sistema.get("declividade", 0.0),
            hvar_max=dados_sistema.get("hvar_max", 2.0)
        )
    except Exception:
        comprimento_lateral_m = 0.0

    resultado_perda = calculador.calcular_perda_carga(
        diametro_mm=dados_sistema.get("diametro_lateral_m", 0.016) * 1000.0,
        vazao_gotejador_lh=dados_sistema["vazao_emissor_qa"],
        espacamento_m=dados_sistema["espacamento_plantas_m"],
        comprimento_m=comprimento_lateral_m
    )

    if "erro" in resultado_perda:
        perda_carga_total_mca = 0.0
    else:
        perda_carga_total_mca = resultado_perda.get('perda_carga_mca', 0.0)

    return {
        "eto": eto,
        "cad": cad,
        "irn_max": irn_max,
        "turno_rega_max_dias": turno_rega_max_dias,
        "fl": fl,
        "itn": itn,
        "analise": analise,
        "ti_horas": ti_horas,
        "np_emissores": np_emissores,
        "tempo_irrigacao_calculado_minutos": tempo_irrigacao_calculado_minutos,
        "agenda_rega": agenda_rega,
        "comprimento_lateral_m": comprimento_lateral_m,
        "perda_carga_total_mca": perda_carga_total_mca,
        "deficit_pressao_vapor_kpa": deficit_pressao_vapor_kpa
    }




@app.route('/api/sensor', methods=['POST'])
def receber_dados_sensor():
    dados_recebidos = request.get_json()
    if not dados_recebidos or 'umidade' not in dados_recebidos:
        return jsonify({"erro": "O campo 'umidade' é obrigatório."}), 400

    umidade = float(dados_recebidos['umidade'])
    ultima_leitura = get_ultima_leitura()
    temperatura_max = 31.0
    temperatura_min = 19.0
    if ultima_leitura:
        temperatura_max = ultima_leitura['temperatura_max']
        temperatura_min = ultima_leitura['temperatura_min']

    if 'temperatura_max' in dados_recebidos:
        temperatura_max = float(dados_recebidos['temperatura_max'])
    if 'temperatura_min' in dados_recebidos:
        temperatura_min = float(dados_recebidos['temperatura_min'])

    codigo_projeto = dados_recebidos.get('codigo_projeto', "PROJ-DEFAULT")
    calc = _calcular_engenharia(temperatura_max, temperatura_min, umidade, 0.5, codigo_projeto=codigo_projeto)

    insert_leitura(
        codigo_projeto=codigo_projeto,
        umidade=umidade,
        temperatura_max=temperatura_max,
        temperatura_min=temperatura_min,
        status_solo="Normal",
        tempo_irrigacao_calculado=0.0,
        eto_calculada=calc["eto"],
        cad_calculada=calc["cad"],
        irn_calculada=calc["irn_max"],
        comprimento_lateral_m=calc["comprimento_lateral_m"],
        perda_carga_total_mca=calc["perda_carga_total_mca"]
    )
    return jsonify({"status": "sucesso"}), 201

@app.route('/api/culturas', methods=['GET'])
def listar_culturas():
    culturas = get_culturas()
    return jsonify(culturas), 200
