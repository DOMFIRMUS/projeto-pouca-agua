import pytest
from models.irrigacao import CalculadorIrrigacao

def test_orquestrar_comprimento_declive_fallback():
    calc = CalculadorIrrigacao()
    # Testar que o fluxo cai corretamente nos fallbacks e levanta as exceções necessárias
    # Ex: test_orquestrar_comprimento_declive deve ignorar ValueError e KeyError e cair em III
    # Para o perfil IIa
    # condicao = So / (k_linha * (L ** 1.75)) não estando entre 0 e 1, deve levantar ValueError e ser catched.
    # vamos usar So grande, para gerar erro no Tipo IIa.
    pressao_h = 10.0
    h_var_fraction = 0.2
    k_linha = 1.0 # grande, So pequeno,
    declividade_so = 100.0 # Muito maior

    # Se IIa falhar, vai pro IIb.
    # Precisamos achar os parametros que façam IIa, IIb, IIc, IId falharem, caindo no III.

    l_iii, perfil = calc.orquestrar_comprimento_declive(pressao_h, h_var_fraction, k_linha, declividade_so)
    print(l_iii, perfil)
