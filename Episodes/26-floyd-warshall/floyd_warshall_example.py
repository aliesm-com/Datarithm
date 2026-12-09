INF = float("inf")


def floyd_warshall(dist):
    n = len(dist)
    dist = [row.copy() for row in dist]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    #       A    B    C    D
    graph = [[0,   3,   INF, 7],
             [8,   0,   2,   INF],
             [5,   INF, 0,   1],
             [2,   INF, INF, 0]]
    for name, row in zip("ABCD", floyd_warshall(graph)):
        print(name, row)

    # Edge case: a negative number on the diagonal means a negative cycle
    result = floyd_warshall([[0, 1], [-2, 0]])
    print("negative cycle?", any(result[i][i] < 0 for i in range(2)))
