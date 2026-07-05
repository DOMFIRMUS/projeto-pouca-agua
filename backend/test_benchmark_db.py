import pytest
import time
from database import init_db, get_db_connection

def test_init_db_performance():
    # Setup
    conn = get_db_connection()
    cursor = conn.cursor()
    # clean up the table if it exists
    cursor.execute("DROP TABLE IF EXISTS projetos_metadados")
    cursor.execute("CREATE TABLE projetos_metadados (id INTEGER PRIMARY KEY)")
    conn.commit()
    conn.close()

    start_time = time.time()
    init_db()
    end_time = time.time()
    print(f"Time taken for init_db: {end_time - start_time:.4f}s")
    assert (end_time - start_time) < 1.0 # Should be fast
