import sys

with open('backend/app.py', 'r') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    if line.strip() == '"deficit_pressao_vapor_kpa": calc.get("deficit_pressao_vapor_kpa", 0.0),':
        pass
    else:
        new_lines.append(line)

with open('backend/app.py', 'w') as f:
    f.writelines(new_lines)
