import re

with open('backend/database.py', 'r') as f:
    content = f.read()

pattern2 = r"(\s+for col, tipo in novas_colunas\.items\(\):\n\s*if col not in columns:\n\s*try:\n\s*cursor\.execute\(f'ALTER TABLE projetos_metadados ADD COLUMN \{col\} \{tipo\}'\)\n\s*except Exception as e:\n\s*pass)"

def replacer2(match):
    indent = match.group(0).split('for')[0]
    return f"""{indent.lstrip()}cursor.execute('BEGIN TRANSACTION')
{match.group(0)}
{indent}cursor.execute('COMMIT')"""

new_content = re.sub(pattern2, replacer2, content)

with open('backend/database.py', 'w') as f:
    f.write(new_content)
