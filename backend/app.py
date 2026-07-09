# backend/app.py
from flask import Flask, jsonify, request
from flask_cors import CORS
import math
from backend.models.irrigacao import CalculadorIrrigacao

app = Flask(__name__)
CORS(app)

calculador = CalculadorIrrigacao()

@app.route("/")
def index():
    return jsonify({"status": "ok"})

@app.route("/api/hidraulica", methods=["POST"])
def processar_hidraulica():
    dados = request.get_json()
    if not dados:
        return jsonify({"erro": "Nenhum dado enviado"}), 400

    has_basic = all(key in dados for key in ['diametro_mm', 'vazao_gotejador_lh', 'espacamento_m', 'comprimento_m'])
    has_advanced = any(key in dados for key in ['declividade', 'So', 'k_linha', 'L_estimado', 'H', 'Hvar'])

    resposta = {}

    if has_basic:
        try:
            diametro_mm = float(dados['diametro_mm'])
            vazao_gotejador_lh = float(dados['vazao_gotejador_lh'])
            espacamento_m = float(dados['espacamento_m'])
            comprimento_m = float(dados['comprimento_m'])

            resultado_basico = calculador.calcular_perda_carga(
                diametro_mm, vazao_gotejador_lh, espacamento_m, comprimento_m
            )
            if "erro" in resultado_basico:
                return jsonify(resultado_basico), 400

            resposta.update(resultado_basico)
        except ValueError:
            return jsonify({"erro": "Todos os parâmetros básicos devem ser números válidos."}), 400

    if has_advanced:
        try:
            So = float(dados.get('So', 0))
            k_linha = float(dados.get('k_linha', 0))
            L_estimado = float(dados.get('L_estimado', 0))
            if So and k_linha and L_estimado:
                classificacao = calculador.classificar_perfil_pressao(So, k_linha, L_estimado)
                resposta["classificacao"] = classificacao
        except ValueError:
            pass

    if not has_advanced and not has_basic:
        return jsonify({"erro": "Parâmetros insuficientes para realizar cálculos hidráulicos."}), 400

    return jsonify(resposta), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
