import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == "\"irrigacao_total_necessaria_mm\": calc.get(\"itn\", 0.0)" and i > 475 and i < 485:
        new_lines.append(line)
        new_lines.append("        }\n")
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
