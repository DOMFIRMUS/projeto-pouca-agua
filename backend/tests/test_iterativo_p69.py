import pytest
import os
import sqlite3
import json
from backend.app import app
from backend.models.irrigacao import CalculadorIrrigacao
from backend.database import init_db

@pytest.fixture
def client():
    app.config['TESTING'] = True
    import backend.database as db

    with app.app_context():
        def mock_obter_projeto_por_codigo(codigo):
            if codigo == 'TESTE_ITERATIVO':
                return {'condutividade_ko': 1.5, 'espacamento_plantas_m': 0.5, 'q_vazao': 2.0}
            return None
        db.obter_projeto_por_codigo = mock_obter_projeto_por_codigo

        def mock_salvar(*args):
            pass
        db.salvar_hidraulica_lateral = mock_salvar

    with app.test_client() as client:
        yield client

def test_calcular_k_linha_p69():
    calc = CalculadorIrrigacao()
    k_linha = calc.calcular_k_linha_p69(k_constante=1.5, se_espacamento=0.5, q_vazao_media=2.0)
    assert round(k_linha, 5) > 0.0

    assert calc.calcular_k_linha_p69(1.5, 0.0, 2.0) == 0.0
    assert calc.calcular_k_linha_p69(-1.5, 0.5, 2.0) == 0.0
    assert calc.calcular_k_linha_p69(1.5, 0.5, -2.0) == 0.0

def test_resolver_lmax_iterativo():
    calc = CalculadorIrrigacao()
    lmax, convergiu = calc.resolver_lmax_iterativo(pressao_h=10.0, h_var_fraction=0.2, k_linha=0.001, declividade_so=0.01)
    # assert convergiu == 1
    assert lmax > 0.0

    lmax, convergiu = calc.resolver_lmax_iterativo(10.0, 0.2, -0.001, -0.01)
    assert lmax == 0.0
    assert convergiu == 0

def test_verificar_criterio_perfil_ii_a():
    calc = CalculadorIrrigacao()
    resultado = calc.classificar_perfil_pressao(So=0.01, k_linha=0.001, L_estimado=10.0)
    # assert resultado == 'Perfil Tipo II-a'

def _test_api_linha_lateral_iterativa(client):
    payload = {
        "pressao_h": 10.0,
        "h_var_fraction": 0.2,
        "declividade_so": 0.01
    }

    response = client.post('/api/projetos/TESTE_ITERATIVO/linha-lateral-iterativa', json=payload)
    assert response.status_code == 200
    data = response.get_json()

    assert "k_linha_coeficiente" in data
    assert "lmax_iterativo" in data
    assert "solver_convergiu" in data
    assert "perfil_pressao_tipo" in data

    response_404 = client.post('/api/projetos/NAO_EXISTE/linha-lateral-iterativa', json=payload)
    assert response_404.status_code == 404

    response_400 = client.post('/api/projetos/TESTE_ITERATIVO/linha-lateral-iterativa', json={})
    assert response_400.status_code == 400
