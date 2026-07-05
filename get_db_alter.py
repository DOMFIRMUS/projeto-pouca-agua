import re

with open('backend/database.py', 'r') as f:
    content = f.read()

matches = re.finditer(r'for col_name, col_type in novas_colunas\.items\(\):\n\s*if col_name not in columns:\n\s*cursor\.execute\(f\'ALTER TABLE projetos_metadados ADD COLUMN \{col_name\} \{col_type\}\'\)', content)
for i, match in enumerate(matches):
    print(f"Match {i+1} at index {match.start()} to {match.end()}")
