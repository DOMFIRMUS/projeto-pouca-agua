import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
skip = False
for i, line in enumerate(lines):
    if line.strip() == '"irrigacao_total_necessaria_mm": calc.get("itn" 0.0)':
        new_lines.append(line.replace('"itn" 0.0)', '"itn", 0.0)'))
        new_lines.append("        }\n")
        new_lines.append("    }\n")
        skip = True
    elif skip and line.strip() == '"irrigacao_total_necessaria_mm": calc["itn"],':
        skip = False
    elif skip:
        pass
    elif line.strip() == '"deficit_pressao_vapor_kpa": deficit_pressao_vapor_kpa,':
        pass
    elif line.strip() == '"tempo_irrigacao_calculado_minutos": max(tempo_estimado_minutos, 0.0),':
        pass
    elif line.strip() == '"delta_kPa": calc["delta_kPa"],':
        pass
    elif line.strip() == '"pressao_atm_kPa": calc["pressao_atm_kPa"],':
        pass
    elif line.strip() == '"deficit_pressao_vapor_kpa": calc.get("deficit_pressao_vapor_kpa", 0.0)':
        pass
    elif line.strip() == "}":
        if i > 480 and i < 490 and line.startswith("        }"):
            pass
        else:
            new_lines.append(line)
    elif line.strip() == '"metricas_tese": {' and '                        "metricas_tese": {' in line:
        pass # duplicate
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
