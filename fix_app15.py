import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "pass # end if diametro_mm" and i > 1020 and i < 1030:
        new_lines.append("            return jsonify({\"erro\": f\"Campo obrigatório '{campo}' faltando.\"}), 400\n")
        new_lines.append(line)
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
