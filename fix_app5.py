import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == '"irrigacao_total_necessaria_mm": calc["itn"],':
        pass
    elif line.strip() == '"evapotranspiracao_referencia_mm_dia": eto,':
        pass
    elif line.strip() == '"capacidade_agua_disponivel_solo_mm": cad,':
        pass
    elif line.strip() == '"irrigacao_real_necessaria_max_mm": irn_max,':
        pass
    elif line.strip() == '"tempo_irrigacao_calculado_minutos": tempo_irrigacao_calculado_minutos,':
        pass
    elif line.strip() == '"tempo_irrigacao_horas": ti_horas,':
        pass
    elif line.strip() == '"numero_emissores_por_planta": np_emissores,':
        pass
    elif line.strip() == '"fracao_lixiviacao": fl,':
        pass
    elif line.strip() == '"irrigacao_total_necessaria_mm": itn,':
        pass
    elif line.strip() == '"irrigacao_total_necessaria_mm": itn':
        pass
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
