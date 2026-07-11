import pytest
from backend.app import app
import json

@pytest.fixture
def client():
    app.config['TESTING'] = True

    import backend.database as db
    import tempfile, os
    fd, path = tempfile.mkstemp()
    db.DB_PATH = path
    db.init_db()

    with app.test_client() as client:
        yield client

    os.close(fd)
    os.remove(path)

def test_criar_projeto_mock_success(client):
    payload = {"codigo_projeto": "MOCK-1"}
    response = client.post('/api/projetos', json=payload)

    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['mensagem'] == 'Projeto cadastrado com sucesso'

def test_criar_projeto_mock_missing_codigo(client):
    payload = {"other_field": "MOCK-1"}
    response = client.post('/api/projetos', json=payload)

    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['erro'] == 'codigo_projeto é obrigatório'

def test_criar_projeto_mock_no_payload(client):
    response = client.post('/api/projetos', data="", content_type='application/json')

    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['erro'] == 'codigo_projeto é obrigatório'
