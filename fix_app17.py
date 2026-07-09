import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "payload = request.get_json() or {}" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "cc = payload.get(\"theta_cc\")" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "pmp = payload.get(\"theta_pmp\")" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "fator_f = payload.get(\"fator_f\")" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "pe = payload.get(\"pe\", 0.0)" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "tipo = payload.get(\"tipo_irrigacao\", \"total\")" and i > 1270 and i < 1285:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "if cc is None or pmp is None or fator_f is None or float(cc) < 0 or float(pmp) < 0 or float(fator_f) < 0:" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "return jsonify({\"erro\": \"Dados de entrada invalidos ou negativos\"}), 400" and i > 1270 and i < 1290:
        new_lines.append(line.replace("            ", "        "))
    elif line.strip() == "conn = obter_conexao()" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "cursor = conn.cursor()" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "cursor.execute(\"SELECT profundidade_z FROM projetos_metadados WHERE codigo_projeto = ?\", (codigo_projeto,))" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "row = cursor.fetchone()" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "conn.close()" and i > 1270 and i < 1290:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "if row is None:" and i > 1270 and i < 1295:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "return jsonify({\"erro\": \"Projeto nao encontrado\"}), 404" and i > 1270 and i < 1295:
        new_lines.append(line.replace("            ", "        "))
    elif line.strip() == "z = row[0] if row[0] is not None else 0.40 # Fallback seguro de engenharia" and i > 1270 and i < 1295:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "calculador = CalculadorIrrigacao()" and i > 1270 and i < 1300:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "cad = calculador.calcular_cad(cc, pmp, z)" and i > 1270 and i < 1300:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "irn = calculador.calcular_irn_p58(cad, fator_f, pe, tipo)" and i > 1270 and i < 1300:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "salvar_dados_solo_p58(codigo_projeto, fator_f, pe, tipo, cad, irn)" and i > 1270 and i < 1300:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "return jsonify({" and i > 1270 and i < 1305:
        new_lines.append(line.replace("        ", "    "))
    elif line.strip() == "\"status\": \"sucesso\"," and i > 1270 and i < 1305:
        new_lines.append(line.replace("            ", "        "))
    elif line.strip() == "\"metadados\": resultado" and i > 1270 and i < 1305:
        new_lines.append(line.replace("            ", "        "))
    elif line.strip() == "}), 200" and i > 1270 and i < 1305:
        new_lines.append(line.replace("        ", "    "))
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
