import sqlite3
import time
import os

if os.path.exists('test.db'):
    os.remove('test.db')

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# Create table
cursor.execute("CREATE TABLE projetos_metadados (id INTEGER PRIMARY KEY)")

# N+1 approach
novas_colunas = {f'col_{i}': 'TEXT' for i in range(100)}

start_n1 = time.time()
for col_name, col_type in novas_colunas.items():
    cursor.execute(f"ALTER TABLE projetos_metadados ADD COLUMN {col_name} {col_type}")
conn.commit()
end_n1 = time.time()

print(f"N+1 time (disk): {end_n1 - start_n1:.5f}s")
conn.close()

if os.path.exists('test.db'):
    os.remove('test.db')

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# Create table
cursor.execute("CREATE TABLE projetos_metadados (id INTEGER PRIMARY KEY)")
conn.commit()

# Recreation approach
start_recreate = time.time()
# SQLite doesn't natively support adding multiple columns in a single ALTER TABLE statement, but we can do it by creating a new table and copying data
columns_def = ", ".join([f"{col} {typ}" for col, typ in novas_colunas.items()])
cursor.execute(f"CREATE TABLE new_projetos_metadados (id INTEGER PRIMARY KEY, {columns_def})")
cursor.execute("INSERT INTO new_projetos_metadados (id) SELECT id FROM projetos_metadados")
cursor.execute("DROP TABLE projetos_metadados")
cursor.execute("ALTER TABLE new_projetos_metadados RENAME TO projetos_metadados")
conn.commit()
end_recreate = time.time()

print(f"Recreate time (disk): {end_recreate - start_recreate:.5f}s")
conn.close()
