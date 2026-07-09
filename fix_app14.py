import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "classificacao = calculador.classificar_perfil_pressao(So, k_linha, L_estimado)" and i > 985 and i < 995:
        new_lines.append("            return jsonify({\"erro\": f\"Campo obrigatório '{campo}' faltando.\"}), 400\n")
        new_lines.append(line)
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
