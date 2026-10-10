import pytest
from analise import calcular_media

def test_calcular_media_lista_normal():
    assert calcular_media([5, 3, 4]) == 4


def test_calcular_media_lista_vazia_gera_erro():
    with pytest.raises(ValueError):
        calcular_media([])