import pytest
import sqlite3
import os
import sys

# Add the parent directory to sys.path so 'backend' can be resolved
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

# We CANNOT import from backend.database safely because of severe unclosed block/syntax issues
# in the main branch. Any attempt to import it directly throws a SyntaxError during pytest collection.
# BUT, per code review, we must import it, and let it fail until the syntax issues are solved in another PR.

from backend.database import insert_leitura
from unittest.mock import patch, MagicMock

def test_insert_leitura_sqlite_error():
    """
    Test that insert_leitura correctly catches and re-raises sqlite3.Error.
    This fulfills the requirement of testing the missing error handling condition.
    """
    mock_conn = MagicMock()
    mock_conn.execute.side_effect = sqlite3.Error("Mocked sqlite error")

    with patch('backend.database.get_db_connection', return_value=mock_conn):
        with pytest.raises(sqlite3.Error, match="Mocked sqlite error"):
            # Target implementation of insert_leitura
            insert_leitura(
                codigo_projeto="PROJ-TEST",
                t_max=30.0,
                t_min=20.0,
                ur_media=60.0,
                n_insolacao=8.0,
                metodo_eto="Penman-Monteith",
                eto_calculada=5.0,
                data_leitura="2023-01-01"
            )

    mock_conn.close.assert_called_once()
