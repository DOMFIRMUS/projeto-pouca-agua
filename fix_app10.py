import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "if 'So' in dados and 'k_linha' in dados and 'L_estimado' in dados:":
        pass
    elif line.strip() == "def obter_hidraulica():":
        pass
    elif line.strip() == "def processar_hidraulica():":
        new_lines.append("def obter_hidraulica():\n")
    elif line.strip() == "dados = request.get_json()" and i > 785 and i < 795:
        pass
    elif line.strip() == "if not dados:" and i > 785 and i < 795:
        pass
    elif line.strip() == "return jsonify({\"erro\": \"Nenhum dado enviado\"}), 400" and i > 785 and i < 795:
        pass
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
