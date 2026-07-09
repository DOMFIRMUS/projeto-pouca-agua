import pytest
from backend.app import app
import json

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hidraulica_basic(client):
    payload = {
        "diametro_mm": 16.0,
        "vazao_gotejador_lh": 2.0,
        "espacamento_m": 0.5,
        "comprimento_m": 50.0
    }
    response = client.post('/api/hidraulica', data=json.dumps(payload), content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'perda_carga_mca' in data or 'perda_carga_total_hf_mca' in data or 'fator_lambda' in data
