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