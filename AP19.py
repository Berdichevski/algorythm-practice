n, m, k = map(int, input().split())
matrix = [["0" for i in range(m)] for j in range(n)]

for i in range(k):
    x, y = map(int, input().split())
    x, y = x-1, y-1
    matrix[x][y] = "*"

    if (x > 0) and (matrix[x-1][y] != "*"): matrix[x-1][y] = str(int(matrix[x-1][y]) + 1)

    if (y > 0) and (matrix[x][y-1] != "*"): matrix[x][y-1] = str(int(matrix[x][y-1]) + 1)

    if (x+1 < n) and (matrix[x+1][y] != "*"): matrix[x+1][y] = str(int(matrix[x+1][y]) + 1)

    if (y+1 < m) and (matrix[x][y+1] != "*"): matrix[x][y+1] = str(int(matrix[x][y+1]) + 1)

    if (x > 0) and (y > 0) and (matrix[x-1][y-1] != "*"): matrix[x-1][y-1] = str(int(matrix[x-1][y-1]) + 1)

    if (x+1 < n) and (y+1 < m) and (matrix[x+1][y+1] != "*"): matrix[x+1][y+1] = str(int(matrix[x+1][y+1]) + 1)

    if (x > 0) and (y+1 < m) and (matrix[x-1][y+1] != "*"): matrix[x-1][y+1] = str(int(matrix[x-1][y+1]) + 1)

    if (x+1 < n) and (y > 0) and (matrix[x+1][y-1] != "*"): matrix[x+1][y-1] = str(int(matrix[x+1][y-1]) + 1)

for i in range (n):
    print(' '.join(matrix[i]))





