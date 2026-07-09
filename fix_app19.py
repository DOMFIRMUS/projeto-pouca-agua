import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "salvar_dados_solo_p58(codigo_projeto, fator_f, pe, tipo, cad, irn)" and i > 1295 and i < 1305:
        new_lines.append("    salvar_dados_solo_p58(codigo_projeto, fator_f, pe, tipo, cad, irn)\n")
    elif line.strip() == "z = row[0] if row[0] is not None else 0.40 # Fallback seguro de engenharia" and i > 1290 and i < 1300:
        new_lines.append("    z = row[0] if row[0] is not None else 0.40 # Fallback seguro de engenharia\n")
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
