import pytest
from analise import calcular_media, filtrar_baixas

def test_calcular_media_lista_normal():
    assert calcular_media([5, 3, 4]) == 4


def test_calcular_media_lista_vazia_gera_erro():
    with pytest.raises(ValueError):
        calcular_media([])


def test_filtrar_baixas_inclui_nota_2_e_exclui_nota_3():
    avaliacoes = [
        {"resposta": "Resposta com nota 2", "nota": 2},
        {"resposta": "Resposta com nota 3", "nota": 3},
    ]

    baixas = filtrar_baixas(avaliacoes)

    assert len(baixas) == 1
    assert baixas[0]["nota"] == 2