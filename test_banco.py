import sqlite3

import pytest

from banco import conectar, criar_tabelas, importar_csv, curadores_com_mais_notas_baixas


def test_importar_duas_vezes_nao_duplica(tmp_path):
    csv_arquivo = tmp_path / "avaliacoes.csv"
    csv_arquivo.write_text(
        "pergunta,resposta,nota,categoria,curador\n"
        "Pergunta 1,Resposta 1,5,suporte,Ana\n"
        "Pergunta 2,Resposta 2,2,entrega,Bruno\n",
        encoding="utf-8",
    )
    conexao = conectar(tmp_path / "teste.db")
    criar_tabelas(conexao)

    importar_csv(conexao, csv_arquivo)
    importar_csv(conexao, csv_arquivo)

    total_avaliacoes = conexao.execute("SELECT COUNT(*) FROM avaliacoes").fetchone()[0]
    total_curadores = conexao.execute("SELECT COUNT(*) FROM curadores").fetchone()[0]
    conexao.close()

    assert total_avaliacoes == 2
    assert total_curadores == 2
    

def test_check_rejeita_nota_fora_da_faixa(tmp_path):
    conexao = conectar(tmp_path / "teste.db")
    criar_tabelas(conexao)
    conexao.execute("INSERT INTO curadores (nome) VALUES (?)", ("Ana",))

    with pytest.raises(sqlite3.IntegrityError, match="CHECK"):
        conexao.execute(
            "INSERT INTO avaliacoes (pergunta, resposta, nota, categoria, curador_id) "
            "VALUES (?, ?, ?, ?, ?)",
            ("Pergunta", "Resposta", 7, "suporte", 1),
        )

    conexao.close()

def test_ranking_de_notas_baixas_coloca_curador_certo_em_primeiro(tmp_path):
    csv_arquivo = tmp_path / "avaliacoes.csv"
    csv_arquivo.write_text(
        "pergunta,resposta,nota,categoria,curador\n"
        "Pergunta 1,Resposta 1,1,suporte,Aline\n"
        "Pergunta 2,Resposta 2,2,suporte,Aline\n"
        "Pergunta 3,Resposta 3,2,entrega,Ana\n"
        "Pergunta 4,Resposta 4,3,entrega,Ana\n"
        "Pergunta 5,Resposta 5,5,compras,Bruno\n"
        "Pergunta 6,Resposta 6,5,compras,Bruno\n"
        "Pergunta 7,Resposta 7,5,compras,Bruno\n",
        encoding="utf-8",
    )
    conexao = conectar(tmp_path / "teste.db")
    criar_tabelas(conexao)
    importar_csv(conexao, csv_arquivo)

    ranking = curadores_com_mais_notas_baixas(conexao)
    conexao.close()

    assert ranking == [("Aline", 2), ("Ana", 1)]