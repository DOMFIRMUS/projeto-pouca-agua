# -*- coding: utf-8 -*-
import math
# backend/app.py
import os
import sqlite3
import json
from flask import Flask, jsonify, request
import sqlite3
from backend.database import init_db, salvar_dados_solo_p58
from backend.models.irrigacao import CalculadorIrrigacao
from backend.models.irrigacao import CalculadorIrrigacao
import datetime
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, get_bancos, insert_banco, delete_banco, insert_projeto


from backend.database import obter_projeto_por_codigo, obter_resumo_hidraulico, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, insert_projeto
from backend.database import init_db, obter_projeto_por_codigo, obter_resumo_hidraulico, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_bancos, insert_banco, delete_banco
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, insert_projeto
from backend.database import obter_projeto_por_codigo, obter_resumo_hidraulico, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, insert_projeto_metadados, get_projeto_metadados
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_bancos, insert_banco, delete_banco
from backend.database import obter_projeto_por_codigo, obter_resumo_hidraulico, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, insert_projeto, get_projeto_metadados, get_bancos, insert_banco, delete_banco, insert_projeto_metadados
from backend.database import init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, get_bancos, insert_banco, delete_banco, insert_projeto
from backend.database import obter_projeto_por_codigo, obter_resumo_hidraulico, init_db, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_projeto_metadados, insert_projeto
from backend.database import init_db, obter_projeto_por_codigo, obter_resumo_hidraulico, insert_leitura, get_ultima_leitura, update_leitura_status, get_historico, seed_culturas, get_culturas, get_bancos, insert_banco, delete_banco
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

def _calcular_engenharia(temperatura_max, temperatura_min, umidade_atual, ce_agua_ds_m, metodo_eto='hargreaves'):
    pass


@app.route('/api/sensor', methods=['POST'])
def receber_dados_sensor():
    dados_recebidos = request.get_json()
    if not dados_recebidos or 'umidade' not in dados_recebidos:
        return jsonify({"erro": "O campo 'umidade' é obrigatório."}), 400

    umidade = float(dados_recebidos['umidade'])

    # Obtém as temperaturas da última leitura se não forem enviadas
    ultima_leitura = get_ultima_leitura()

    temperatura_max = 31.0 # Valor padrão caso seja a primeira leitura
    temperatura_min = 19.0 # Valor padrão caso seja a primeira leitura

    if ultima_leitura:
        temperatura_max = ultima_leitura['temperatura_max']
        temperatura_min = ultima_leitura['temperatura_min']

    if 'temperatura_max' in dados_recebidos:
        temperatura_max = float(dados_recebidos['temperatura_max'])
    if 'temperatura_min' in dados_recebidos:
        temperatura_min = float(dados_recebidos['temperatura_min'])


    calc = {
        "eto": 0.0,
        "cad": 0.0,
        "irn_max": 0.0,
        "comprimento_lateral_m": 0.0,
        "perda_carga_total_mca": 0.0
    }

    codigo_projeto = dados_recebidos.get('codigo_projeto', None)
    calc = _calcular_engenharia(temperatura_max, temperatura_min, umidade, 0.5, codigo_projeto=codigo_projeto)

    import datetime
    insert_leitura(
        "PROJ-DEFAULT",
        temperatura_max,
        temperatura_min,
        umidade,
        8.0,
        "hargreaves",
        calc["eto"],
        datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    return jsonify({"status": "sucesso", "mensagem": "Métricas de campo atualizadas e inseridas no banco de dados."}), 200

@app.route('/api/historico', methods=['GET'])
def obter_historico():
    historico = get_historico()
    return jsonify(historico), 200


@app.route('/api/bancos', methods=['GET', 'POST'])
def gerenciar_bancos():
    if request.method == 'GET':
        pass


@app.route('/api/projetos/<string:codigo_projeto>/cultura', methods=['POST'])
def vincular_cultura(codigo_projeto):
    """
    Rotina 2 - Vínculo de Kc
    """
@app.route('/api/hidraulica', methods=['POST'])
def processar_hidraulica():
    dados = request.get_json()
    if not dados: return jsonify({"erro": "Nenhum dado enviado"}), 400
    pass

@app.route('/api/perda_carga', methods=['POST'])
def perda_carga():
    dados = request.get_json()
    if not dados or 'cultura_id' not in dados or 'estagio_selecionado' not in dados:
        return jsonify({"erro": "Os campos 'cultura_id' e 'estagio_selecionado' são obrigatórios."}), 400

    projeto = get_projeto_metadados(codigo_projeto)
    if not projeto:
        return jsonify({"erro": "Projeto inexistente. Configure os metadados primeiro."}), 404

    try:
        cultura_id = int(dados['cultura_id'])
        estagio_selecionado = str(dados['estagio_selecionado'])

        culturas = get_culturas()
        cultura_selecionada = next((c for c in culturas if c['id'] == cultura_id), None)
    except Exception as e:
        return jsonify({'erro': str(e)}), 400
    if not dados:
        return jsonify({"erro": "Nenhum dado enviado"}), 400

    tem_perfil = any(k in dados for k in ['So', 'k_linha', 'L_estimado'])
    # Branch logic based on the incoming JSON payload parameters
    if any(k in dados for k in ['So', 'k_linha', 'L_estimado']):
        if not ('So' in dados and 'k_linha' in dados and 'L_estimado' in dados):
            return jsonify({"erro": "Os campos 'So', 'k_linha' e 'L_estimado' são obrigatórios."}), 400

        try:
            So = float(dados['So'])
            k_linha = float(dados['k_linha'])
            L_estimado = float(dados['L_estimado'])
        except ValueError:
            return jsonify({"erro": "Os valores de 'So', 'k_linha' e 'L_estimado' devem ser numéricos."}), 400

        classificacao = calculador.classificar_perfil_pressao(So, k_linha, L_estimado)
        return jsonify({"classificacao": classificacao}), 200

    else:
        campos_obrigatorios = ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m']

    # Determina o fluxo de cálculo com base nos campos recebidos
    if 'So' in dados or 'k_linha' in dados or 'L_estimado' in dados:
        if not ('So' in dados and 'k_linha' in dados and 'L_estimado' in dados):
            return jsonify({"erro": "Os campos 'So', 'k_linha' e 'L_estimado' são obrigatórios."}), 400

        try:
            So = float(dados['So'])
            k_linha = float(dados['k_linha'])
            L_estimado = float(dados['L_estimado'])
        except ValueError:
            return jsonify({"erro": "Os valores de 'So', 'k_linha' e 'L_estimado' devem ser numéricos."}), 400

        classificacao = calculador.classificar_perfil_pressao(So, k_linha, L_estimado)
        return jsonify({"classificacao": classificacao}), 200

    if 'So' in dados_recebidos and 'k_linha' in dados_recebidos and 'L_estimado' in dados_recebidos:
        try:
            So = float(dados_recebidos['So'])
            k_linha = float(dados_recebidos['k_linha'])
            L_estimado = float(dados_recebidos['L_estimado'])
        except ValueError:
            return jsonify({"erro": "Os valores de 'So', 'k_linha' e 'L_estimado' devem ser numéricos."}), 400

    resultado_final = {}

    tem_dados_basicos = all(campo in dados for campo in ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m'])
    tem_dados_topograficos = all(campo in dados for campo in ['So', 'k_linha', 'L_estimado'])

    if not tem_dados_basicos and not tem_dados_topograficos:
        return jsonify({"erro": "Dados insuficientes. Envie os parâmetros básicos (diametro_mm, vazao_gotejador_lh, espacamento_m, comprimento_m) e/ou topográficos (So, k_linha, L_estimado)."}), 400

    tem_perfil = any(k in dados for k in ['So', 'k_linha', 'L_estimado', 'declividade', 'H', 'Hvar'])
    tem_perda = any(k in dados for k in ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m'])
    if not tem_perfil and not tem_perda:
        campos_basicos = ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m']
        for c in campos_basicos:
            if c not in dados:
                if any(k in dados for k in ['So', 'k_linha', 'L_estimado']): return jsonify({"erro": "Os campos 'So', 'k_linha' e 'L_estimado' são obrigatórios."}), 400
                return jsonify({"erro": f"O campo '{c}' é obrigatório."}), 400
    resultado_final = {}
    if tem_perda:
        campos = ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m']
        for c in campos:
            if c not in dados: return jsonify({"erro": f"O campo '{c}' é obrigatório."}), 400
        try:
            resultado_perda = calculador.calcular_perda_carga(float(dados['diametro_mm']), float(dados['vazao_gotejador_lh']), float(dados['espacamento_m']), float(dados['comprimento_m']))
            if "erro" in resultado_perda: return jsonify(resultado_perda), 400
            resultado_final.update(resultado_perda)
        except ValueError: return jsonify({"erro": "Todos os parâmetros devem ser números válidos."}), 400
    if tem_perfil:
        if 'So' not in dados or 'k_linha' not in dados or 'L_estimado' not in dados: return jsonify({"erro": "Os campos 'So', 'k_linha' e 'L_estimado' são obrigatórios."}), 400
        try:
            resultado_final["classificacao"] = calculador.classificar_perfil_pressao(float(dados['So']), float(dados['k_linha']), float(dados['L_estimado']))
        except ValueError: return jsonify({"erro": "Os valores de 'So', 'k_linha' e 'L_estimado' devem ser numéricos."}), 400
    return jsonify(resultado_final), 200

@app.route('/api/projetos/<string:codigo_projeto>/area-sombreada', methods=['POST'])
def calcular_e_salvar_area_sombreada(codigo_projeto):
    try:
        dados = request.get_json()
        if not dados:
            return jsonify({'erro': 'Nenhum dado JSON fornecido'}), 400
    except Exception as e:
        pass

@app.route('/api/projetos/<string:codigo_projeto>/linha-lateral-iterativa', methods=['POST'])
def linha_lateral_iterativa(codigo_projeto):
    """
    Motor de Resolução Iterativa por Ponto Fixo (Eq 58) e Perfil Tipo II-a (Eq 59)
    """
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Nenhum dado fornecido"}), 400

    if 'pressao_h' not in dados or 'h_var_fraction' not in dados or 'declividade_so' not in dados:
        return jsonify({"erro": "Os campos 'pressao_h', 'h_var_fraction' e 'declividade_so' são obrigatórios."}), 400

    projeto = obter_projeto_por_codigo(codigo_projeto)
    if not projeto:
        return jsonify({"erro": "Projeto não encontrado"}), 404

    try:
        pressao_h = float(dados['pressao_h'])
        h_var_fraction = float(dados['h_var_fraction'])
        declividade_so = float(dados['declividade_so'])
    except ValueError:
        return jsonify({"erro": "Parâmetros numéricos inválidos."}), 400

    # Resgatar propriedades das rotinas anteriores: K, Se, q
    K = projeto.get('condutividade_ko')
    Se = projeto.get('espacamento_plantas_m')
    q = projeto.get('q_vazao')

    # Fallback to defaults or return error if missing entirely
    if K is None or Se is None or q is None:
        return jsonify({"erro": "Propriedades anteriores (K, Se, q) não encontradas no projeto. Execute as rotinas precedentes."}), 400

    calculador = CalculadorIrrigacao()

    k_linha = calculador.calcular_k_linha_p69(k_constante=K, se_espacamento=Se, q_vazao_media=q)

    lmax, convergiu = calculador.resolver_lmax_iterativo(
        pressao_h=pressao_h,
        h_var_fraction=h_var_fraction,
        k_linha=k_linha,
        declividade_so=declividade_so
    )

    perfil = calculador.classificar_perfil_pressao(So=declividade_so, k_linha=k_linha, L_estimado=lmax)

    # Persist in DB
    from backend.database import salvar_hidraulica_lateral
    salvar_hidraulica_lateral(codigo_projeto, k_linha, lmax, convergiu, perfil)

    return jsonify({
        "k_linha_coeficiente": round(k_linha, 5),
        "lmax_iterativo": lmax,
        "solver_convergiu": convergiu,
        "perfil_pressao_tipo": perfil
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
