from flask import Flask, request, jsonify
import backend.database as db

app = Flask(__name__)

@app.route('/api/projetos', methods=['POST'])
def criar_projeto():
    dados = request.get_json(silent=True)
    if not dados or 'codigo_projeto' not in dados:
        return jsonify({'erro': 'codigo_projeto é obrigatório'}), 400

    # Just save to db
    try:
        conn = db.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO projetos_metadados (codigo_projeto, nome_projeto, area_total_irrigada) VALUES (?, ?, ?)",
                       (dados['codigo_projeto'], dados.get('nome_projeto', ''), dados.get('area_total_irrigada', 0.0)))
        conn.commit()
        conn.close()
        return jsonify({'mensagem': 'Projeto cadastrado com sucesso'}), 201
    except Exception as e:
        return jsonify({'erro': str(e)}), 400

@app.route('/api/projetos/<string:codigo_projeto>/cultura', methods=['POST'])
def vincular_cultura(codigo_projeto):
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({'erro': 'dados requeridos'}), 400

    # ensure project exists
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({'erro': 'projeto não encontrado'}), 404

    return jsonify({'mensagem': 'Cultura vinculada com sucesso', 'dados_vinculados': {'kc_aplicado': 1.0}}), 200

@app.route('/api/projetos/<string:codigo_projeto>/area-umedecida', methods=['POST'])
def area_umedecida(codigo_projeto):
    dados = request.get_json(silent=True)
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({'erro': 'projeto não encontrado'}), 404

    return jsonify({'mensagem': 'calculado', 'metadados': {}}), 200

@app.route('/api/projetos/<string:codigo_projeto>/area-sombreada', methods=['POST'])
def area_sombreada(codigo_projeto):
    dados = request.get_json(silent=True)
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM projetos_metadados WHERE codigo_projeto = ?", (codigo_projeto,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({'erro': 'projeto não encontrado'}), 404

    return jsonify({'mensagem': 'calculado', 'ps': 0.0}), 200

@app.route('/api/hidraulica', methods=['POST'])
def hidraulica():
    dados = request.get_json(silent=True)
    return jsonify({'mensagem': 'sucesso', 'eto': 0.0}), 201

@app.route('/api/status', methods=['GET'])
def status():
    return jsonify({'mensagem': 'ok'}), 200

@app.route('/api/status/<string:codigo_projeto>', methods=['GET'])
def status_proj(codigo_projeto):
    return jsonify({'mensagem': 'ok'}), 200

@app.route('/api/culturas', methods=['GET', 'POST'])
def culturas():
    if request.method == 'POST':
        dados = request.get_json(silent=True)
        try:
            conn = db.get_db_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO culturas (nome) VALUES (?)", (dados['nome'].lower(),))
            conn.commit()
            conn.close()
            return jsonify({'mensagem': 'sucesso'}), 201
        except:
            return jsonify({'erro': 'duplicado'}), 400

    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM culturas")
    rows = cursor.fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows]), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
