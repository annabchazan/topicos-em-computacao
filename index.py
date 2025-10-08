# =====================================================
# Trabalho 1 - Algoritmos em Grafos
# Problema dos Bombeiros
# =====================================================

# Simulação simples do problema dos bombeiros.
# A ideia é ver como o fogo se espalha e quantos vértices dá pra salvar.

def ler_grafo_trabalho(nome_arquivo):
    with open(nome_arquivo, "r", encoding="utf-8-sig") as arquivo:
        linhas = arquivo.readlines()

    linhas = [l.strip() for l in linhas if l.strip() != ""]

    n_vertices = int(linhas[0])
    n_arestas = int(linhas[1])   # só pra informação mesmo
    fogo_inicial = int(linhas[2])

    grafo = {}
    for i in range(n_vertices):
        grafo[i] = []

    for linha in linhas[3:]:
        partes = linha.split()
        u = int(partes[0])
        v = int(partes[1])
        grafo[u].append(v)
        grafo[v].append(u)

    return grafo, fogo_inicial


def problema_bombeiros(grafo, fogo_inicial, bombeiros):
    queimados = {fogo_inicial}
    defendidos = set()
    intocados = set(grafo.keys()) - queimados

    etapa = 0

    while True:
        etapa += 1
        print("\nEtapa", etapa)

        # procura os vizinhos do fogo pra escolher quem proteger
        candidatos = set()
        for v in queimados:
            for viz in grafo[v]:
                if viz in intocados:
                    candidatos.add(viz)

        if len(candidatos) == 0:
            print("Não há mais ninguém pra proteger. Fogo controlado.")
            break

        # escolhe os vértices mais conectados pra proteger primeiro
        lista_candidatos = list(candidatos)
        lista_candidatos.sort(key=lambda x: len(grafo[x]), reverse=True)

        proteger = []
        for vertice in lista_candidatos:
            if len(proteger) < bombeiros:
                proteger.append(vertice)
            else:
                break

        print("Bombeiros protegeram:", proteger)

        for p in proteger:
            defendidos.add(p)
            if p in intocados:
                intocados.remove(p)

        # espalha o fogo pros vizinhos ainda intocados
        novos_queimados = set()
        for v in queimados:
            for viz in grafo[v]:
                if viz in intocados and viz not in defendidos:
                    novos_queimados.add(viz)

        if len(novos_queimados) == 0:
            print("O fogo parou de se espalhar!")
            break

        queimados.update(novos_queimados)
        for n in novos_queimados:
            if n in intocados:
                intocados.remove(n)

        print("Fogo atingiu:", sorted(list(novos_queimados)))

    salvos = list(defendidos.union(intocados))

    print("\n==== RESULTADO FINAL ====")
    print("Total de etapas:", etapa)
    print("Vértices salvos:", len(salvos))
    print("Lista dos salvos:", sorted(salvos))


if __name__ == "__main__":
    print("=== Problema dos Bombeiros ===")
    arquivo = input("Nome do arquivo (ex: trab1_1.txt): ").strip()
    d = int(input("Número de bombeiros por rodada: "))
    grafo, fogo = ler_grafo_trabalho(arquivo)
    problema_bombeiros(grafo, fogo, d)
