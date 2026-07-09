import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "rn, g, t_media, u2, es_calculado, ea_calculado, delta, gama" and i > 200 and i < 210:
        new_lines.append(line.rstrip() + ")\n")
    elif line.strip() == "rn, g, t_media, u2, es, ea, delta, gama" and i > 220 and i < 235:
        new_lines.append(line.rstrip() + ")\n")
    elif line.strip() == "mes_index=dados_sistema[\"mes_atual\"]" and i > 225 and i < 235:
        pass
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
