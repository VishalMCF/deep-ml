def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    n = len(a)
    m = len(a[0])
    o = len(b[0])

    if(m != len(b)):
        return -1

    result = [[0 for _ in range(o)] for _ in range(n)]

    # print(result)

    for i in range(n):
        for k in range(o):
            for j in range(m):
                result[i][k] += a[i][j]*b[j][k]
    return result
            