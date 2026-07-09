with open('backend/models/irrigacao.py', 'r') as f:
    lines = f.readlines()

new_lines = []
skip = False
for i, line in enumerate(lines):
    if "def calcular_eto_blaney_criddle(self, t_media, mes_index, latitude_sul=-22.0):" in line:
        pass # keep it or skip? The real signature seems to be in 396.
    if i in range(391, 396):
        continue
    new_lines.append(line)

with open('backend/models/irrigacao.py', 'w') as f:
    f.writelines(new_lines)
