import sqlite3
from analise import carregar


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
            curador_id INTEGER NOT NULL REFERENCES curadores(id),
            UNIQUE (pergunta, resposta, curador_id)
        )
    """)
    conexao.commit()


def obter_curador_id(conexao, nome):
    conexao.execute("INSERT OR IGNORE INTO curadores (nome) VALUES (?)", (nome,))
    linha = conexao.execute("SELECT id FROM curadores WHERE nome = ?", (nome,)).fetchone()
    return linha[0]


def importar_csv(conexao, caminho_csv):
    avaliacoes, problemas = carregar(caminho_csv)
    for a in avaliacoes:
        curador_id = obter_curador_id(conexao, a["curador"])
        conexao.execute(
            "INSERT OR IGNORE INTO avaliacoes (pergunta, resposta, nota, categoria, curador_id) "
            "VALUES (?, ?, ?, ?, ?)",
            (a["pergunta"], a["resposta"], a["nota"], a["categoria"], curador_id),
        )
    conexao.commit()
    return problemas


def media_por_categoria(conexao):
    cursor = conexao.execute("""
        SELECT categoria, ROUND(AVG(nota), 2)
        FROM avaliacoes
        GROUP BY categoria
        ORDER BY categoria
    """)
    return cursor.fetchall()


def categorias_abaixo_de_4(conexao):
    cursor = conexao.execute("""
        SELECT categoria, ROUND(AVG(nota), 2)
        FROM avaliacoes
        GROUP BY categoria
        HAVING AVG(nota) < 4
        ORDER BY categoria
""")
    return cursor.fetchall()

def curadores_com_mais_notas_baixas(conexao):
    cursor = conexao.execute("""
        SELECT curadores.nome, COUNT(*)
        FROM avaliacoes
        JOIN curadores ON avaliacoes.curador_id = curadores.id
        WHERE avaliacoes.nota <= 2
        GROUP BY curadores.nome
        ORDER BY COUNT(*) DESC
        LIMIT 3
    """)
    return cursor.fetchall()

def avaliacoes_da_categoria(conexao, categoria):
    cursor = conexao.execute(
        "SELECT pergunta, nota FROM avaliacoes WHERE categoria = ? ORDER BY id",
        (categoria,),
    )
    return cursor.fetchall()

if __name__ == "__main__":
    conexao = conectar("curadoria.db")
    criar_tabelas(conexao)
    problemas = importar_csv(conexao, "avaliacoes.csv")
    total = conexao.execute("SELECT COUNT(*) FROM avaliacoes").fetchone()[0]
    print(f"Linhas ignoradas: {len(problemas)}. Avaliações no banco: {total}.")

    print("Média por categoria:")
    for categoria, media in media_por_categoria(conexao):
        print(f"  {categoria}: {media}")

    print("Média por categoria:")
    for categoria, media in categorias_abaixo_de_4(conexao):
        print(f"  {categoria}: {media}")

    print("Curadores com mais notas até 2:")
    for nome, total in curadores_com_mais_notas_baixas(conexao):
        print(f"  {nome}: {total}")
        
    print("Avaliações da categoria trocas:")
    for pergunta, nota in avaliacoes_da_categoria(conexao, "trocas"):
        print(f"  [{nota}] {pergunta}")
    conexao.close()