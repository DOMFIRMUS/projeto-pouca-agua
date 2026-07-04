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
cursor.execute("BEGIN TRANSACTION")
for col_name, col_type in novas_colunas.items():
    cursor.execute(f"ALTER TABLE projetos_metadados ADD COLUMN {col_name} {col_type}")
conn.commit()
end_n1 = time.time()

print(f"N+1 time (disk, single transaction): {end_n1 - start_n1:.5f}s")
conn.close()
