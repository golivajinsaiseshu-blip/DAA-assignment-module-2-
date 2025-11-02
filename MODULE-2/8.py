def read_matrix(r, c):
    print(f" Enter elements for {r} x {c} matrix:")
    matrix = []
    for i in range(r):
        row = list(map(int, input(f"Enter row {i+1}: ").split()))
        matrix.append(row)
    return matrix

def matrix_product(m1, m2):
    r = len(m1)
    c = len(m2[0])
    result = []
    for i in range(r):
        result.append([0] * c)
    for i in range(r):
        for j in range(c):
            for k in range(len(m2)):
                result[i][j] += m1[i][k] * m2[k][j]
    return result

r1 = int(input("Enter number of rows in Matrix A: "))
c1 = int(input("Enter number of columns in Matrix A: "))
r2 = int(input("Enter number of rows in Matrix B: "))
c2 = int(input("Enter number of columns in Matrix B: "))

if c1 != r2:
    print(" matrix multiplication is not possible ")
else:
    mA = read_matrix(r1, c1)
    mB = read_matrix(r2, c2)
    result = matrix_product(mA, mB)
    
    print(" result :")
    for r in result:
        print(r)
