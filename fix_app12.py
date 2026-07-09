import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "return jsonify({\"erro\": \"Nenhum parâmetro válido enviado.\"}), 400" and i > 940 and i < 950:
        new_lines.append("    else:\n")
        new_lines.append("        return jsonify({\"erro\": \"Nenhum parâmetro válido enviado.\"}), 400\n")
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
