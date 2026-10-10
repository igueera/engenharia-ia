import csv

def carregar(caminho):
    avaliacoes = []
    problemas = []                                                    # novo
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for numero, linha in enumerate(leitor, start=2):
            try:
                nota = int(linha["nota"])
            except (ValueError, TypeError):
                problemas.append({"linha": numero, "motivo": f"nota inválida: {linha['nota']!r}"})
                continue

            if nota < 1 or nota > 5:
                problemas.append({"linha": numero, "motivo": f"nota fora da faixa de 1 a 5: {nota}"})
                continue

            linha["nota"] = nota
            avaliacoes.append(linha)
    return avaliacoes, problemas


def calcular_media(notas):
    if not notas:
        raise ValueError("Não é possível calcular a média de uma lista vazia.")
    return sum(notas) / len(notas)

def agrupar_por_categoria(avaliacoes):
    por_categoria = {}
    for linha in avaliacoes:
        categoria = linha["categoria"]
        if categoria not in por_categoria:
            por_categoria[categoria] = []
        por_categoria[categoria].append(linha["nota"])
    return por_categoria

def filtrar_baixas(avaliacoes):
    baixas = []
    for linha in avaliacoes:
        if linha["nota"] <= 2:
            baixas.append(linha)
    return baixas

def main():
    try:
        avaliacoes, problemas = carregar("avaliacoes.csv")
    except FileNotFoundError:
        print("Erro: não encontrei o arquivo avaliacoes.csv. Rode o script na pasta onde ele está.")
        return

    for problema in problemas:                                        # novo
        print(f"Aviso: linha {problema['linha']} ignorada, {problema['motivo']}")

    if not avaliacoes:
        print("Nenhuma avaliação válida encontrada.")
        return

    notas = []
    for linha in avaliacoes:
        notas.append(linha["nota"])
    print(f"Nota média geral: {calcular_media(notas):.2f}")

    print("Nota média por categoria:")
    for categoria, lista in agrupar_por_categoria(avaliacoes).items():
        print(f"  {categoria}: {calcular_media(lista):.2f}")

    print("Respostas com nota menor ou igual a 2:")
    for linha in filtrar_baixas(avaliacoes):
        print(f"  [{linha['nota']}] {linha['resposta']}")

if __name__ == "__main__":
    main()