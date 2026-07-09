import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "if not dados: return jsonify({\"erro\": \"Nenhum dado enviado\"}), 400":
        new_lines.append("            )\n")
        new_lines.append("            return jsonify(resultado), 200\n")
        new_lines.append("        except Exception as e:\n")
        new_lines.append("            return jsonify({'erro': str(e)}), 400\n")
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
