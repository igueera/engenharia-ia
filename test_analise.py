import pytest
from analise import calcular_media, filtrar_baixas, carregar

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


def test_carregar_registra_linha_invalida(tmp_path):
    arquivo = tmp_path / "avaliacoes.csv"
    arquivo.write_text(
        "pergunta,resposta,nota,categoria\n"
        "Pergunta 1,Resposta 1,5,suporte\n"
        "Pergunta 2,Resposta 2,abc,suporte\n"
        "Pergunta 3,Resposta 3,4,entrega\n",
        encoding="utf-8",
    )

    avaliacoes, problemas = carregar(arquivo)

    assert len(avaliacoes) == 2
    assert len(problemas) == 1
    assert problemas[0]["linha"] == 3