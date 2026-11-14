import sqlite3

import pytest

from banco import conectar, criar_tabelas, importar_csv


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