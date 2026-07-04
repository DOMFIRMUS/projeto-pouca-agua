import pytest
from backend.models.irrigacao import CalculadorIrrigacao
from backend.app import app
from backend.database import init_db, get_db_connection, insert_projeto

@pytest.fixture
def client():
    app.config['TESTING'] = True
    # Initializing DB safely
    init_db()
    with app.test_client() as client:
        yield client

@pytest.fixture
def db_conn():
    conn = get_db_connection()
    yield conn
    conn.close()

def test_calcular_kl_localizado_emissor_online_success():
    calc = CalculadorIrrigacao()
    # using inside bounds: 1.08 < razao < 1.75 -> let's use 1.5
    res = calc.calcular_kl_localizado_emissor('online', 0.5, 1.5)
    # kl = 1.935 * (0.5)^0.595 = 1.935 * 0.66205... = 1.2809
    assert round(res['kl_localizado_final'], 1) > 0
    assert res['fora_da_faixa'] is False

def test_calcular_kl_localizado_emissor_out_of_bounds():
    calc = CalculadorIrrigacao()
    res = calc.calcular_kl_localizado_emissor('pastilha', 0.5, 2.0)
    assert res['fora_da_faixa'] is True
    assert res['kl_localizado_final'] > 0

def test_calcular_kl_localizado_emissor_div_zero_protection():
    calc = CalculadorIrrigacao()
    res = calc.calcular_kl_localizado_emissor('bobi', 0.0, 1.5)
    assert res['kl_localizado_final'] == 0.0
    assert res['fora_da_faixa'] is False

def test_calcular_perda_conector_hfc_success():
    calc = CalculadorIrrigacao()
    res = calc.calcular_perda_conector_hfc(4.0, 4.0, 10.0, 15.0, 1.5)
    assert isinstance(res, float)
    assert res > 0

def test_calcular_perda_conector_hfc_div_zero_protection():
    calc = CalculadorIrrigacao()
    res = calc.calcular_perda_conector_hfc(0.0, 4.0, 10.0, 15.0, 1.5)
    assert res == 0.0

def test_calcular_perda_conector_hfc_negative_val_protection():
    calc = CalculadorIrrigacao()
    res = calc.calcular_perda_conector_hfc(4.0, -4.0, 10.0, 15.0, 1.5)
    assert res == 0.0

def test_api_perdas_localizadas_success(client, db_conn):
    # Setup test project
    codigo = "TEST_PERDAS"
    dados = {
        'codigo_projeto': codigo,
        'nome_projeto': 'Test',
        'nome_propriedade': 'Test',
        'nome_proprietario': 'Test',
        'nome_projetista': 'Test',
        'codigo_subunidade': 'SUB1',
        'area_total_irrigada': 100,
        'area_subunidade': 50,
        'data_elaboracao': '2023-01-01'
    }
    insert_projeto(dados)

    payload = {
        'tipo_conexao': 'online',
        'io_obstrucao': 0.5,
        'razao_areas': 1.5,
        'die_entrada': 4.0,
        'dis_saida': 4.0,
        'comprimento_lc': 10.0,
        'diametro_dt': 15.0,
        'velocidade_vt': 1.5
    }

    resp = client.post(f'/api/projetos/{codigo}/perdas-localizadas', json=payload)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['status'] == 'sucesso'
    assert 'kl_localizado_final' in data['perdas_localizadas']
    assert 'hfc_final' in data['perdas_localizadas']

    # Verify DB
    cursor = db_conn.cursor()
    cursor.execute("SELECT * FROM projeto_perdas_localizadas WHERE codigo_projeto = ?", (codigo,))
    row = cursor.fetchone()
    assert row is not None

def test_api_perdas_localizadas_invalid_params(client):
    codigo = "TEST_PERDAS"
    payload = {
        'tipo_conexao': 'online',
        'io_obstrucao': 0.5,
        'razao_areas': 1.5,
        'die_entrada': -4.0, # invalid
        'dis_saida': 4.0,
        'comprimento_lc': 10.0,
        'diametro_dt': 15.0,
        'velocidade_vt': 1.5
    }

    resp = client.post(f'/api/projetos/{codigo}/perdas-localizadas', json=payload)
    assert resp.status_code == 400
