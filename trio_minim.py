
def minTrioDegree(n: int, edges: list[list[int]]) -> int:

    # Crear la matriu d'adjacència
    matriu = [[False] * (n + 1) for _ in range(n + 1)]

    # Calcular els graus dels nodes
    grau = [0] * (n + 1)

    for u, v in edges:
        matriu[u][v] = True
        matriu[v][u] = True

        grau[u] += 1
        grau[v] += 1

    # Inicialitzar el grau mínim
    minim = float('inf')

    # Buscar tots els trios possibles
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            for k in range(j + 1, n + 1):

                # Comprovar si formen un trio
                if matriu[i][j] and matriu[i][k] and matriu[j][k]:

                    # Calcular el grau del trio
                    grau_trio = grau[i] + grau[j] + grau[k] - 6

                    # Actualitzar el mínim
                    if grau_trio < minim:
                        minim = grau_trio

    # Retornar el resultat
    if minim == float('inf'):
        return -1

    return minim

print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3],
                        [1, 4], [2, 5], [3, 6],
                        [4, 5], [5, 6]]))
print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1],
                        [3, 4], [4, 5], [5, 6],
                        [6, 4], [6, 7]]))