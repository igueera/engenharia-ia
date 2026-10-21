import sqlite3



def conectar(caminho):
    conexao = sqlite3.connect(caminho)
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


def criar_tabelas(conexao):
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS curadores (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL UNIQUE
        )
    """)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS avaliacoes (
            id INTEGER PRIMARY KEY,
            pergunta TEXT NOT NULL,
            resposta TEXT NOT NULL,
            nota INTEGER NOT NULL CHECK (nota BETWEEN 1 AND 5),
            categoria TEXT NOT NULL,
            curador_id INTEGER NOT NULL REFERENCES curadores(id)
        )
    """)
    conexao.commit()


if __name__ == "__main__":
    conexao = conectar("curadoria.db")
    criar_tabelas(conexao)
    conexao.close()
    print("Tabelas criadas.")