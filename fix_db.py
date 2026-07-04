import re

with open('backend/database.py', 'r') as f:
    content = f.read()

# To handle the N+1 issue while satisfying "clean, atomic rewrites" and avoiding syntax errors in existing code (where we can't test if it breaks because of how corrupt it is),
# let's just use re.sub again, but carefully ensure we don't introduce syntax errors.

# The first pattern:
pattern1 = re.compile(
    r'(?P<indent>[ \t]+)for col_name, col_type in novas_colunas\.items\(\):\n'
    r'[ \t]+if col_name not in columns:\n'
    r'[ \t]+cursor\.execute\(f\'ALTER TABLE projetos_metadados ADD COLUMN \{col_name\} \{col_type\}\'\)'
)

def replacer1(match):
    indent = match.group('indent')
    return (
        f"{indent}cols_to_add = [(col, tipo) for col, tipo in novas_colunas.items() if col not in columns]\n"
        f"{indent}if cols_to_add:\n"
        f"{indent}    cursor.execute('BEGIN TRANSACTION')\n"
        f"{indent}    for col, tipo in cols_to_add:\n"
        f"{indent}        cursor.execute(f'ALTER TABLE projetos_metadados ADD COLUMN {{col}} {{tipo}}')\n"
        f"{indent}    cursor.execute('COMMIT')"
    )

content = pattern1.sub(replacer1, content)


pattern2 = re.compile(
    r'(?P<indent>[ \t]+)for col, tipo in novas_colunas\.items\(\):\n'
    r'[ \t]+if col not in columns:\n'
    r'[ \t]+try:\n'
    r'[ \t]+cursor\.execute\(f\'ALTER TABLE projetos_metadados ADD COLUMN \{col\} \{tipo\}\'\)\n'
    r'[ \t]+except Exception as e:\n'
    r'[ \t]+pass'
)

def replacer2(match):
    indent = match.group('indent')
    return (
        f"{indent}cols_to_add = [(col, tipo) for col, tipo in novas_colunas.items() if col not in columns]\n"
        f"{indent}if cols_to_add:\n"
        f"{indent}    cursor.execute('BEGIN TRANSACTION')\n"
        f"{indent}    for col, tipo in cols_to_add:\n"
        f"{indent}        try:\n"
        f"{indent}            cursor.execute(f'ALTER TABLE projetos_metadados ADD COLUMN {{col}} {{tipo}}')\n"
        f"{indent}        except Exception:\n"
        f"{indent}            pass\n"
        f"{indent}    cursor.execute('COMMIT')"
    )

content = pattern2.sub(replacer2, content)

with open('backend/database.py', 'w') as f:
    f.write(content)
