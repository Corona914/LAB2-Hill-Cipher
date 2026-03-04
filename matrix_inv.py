import random

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def inver_mult(n, a):
    a0, b0 = n, a
    t0, t = 0, 1
    if b0 == 0: return None
    q, r = divmod(a0, b0)
    while r > 0:
        temp = (t0 - q * t) % n
        t0, t = t, temp
        a0, b0 = b0, r
        if b0 == 0: break
        q, r = divmod(a0, b0)
    return t % n if b0 == 1 else None

def gen_hill(n):
    while True:
        a, b = random.randint(1, n - 1), random.randint(1, n - 1)
        c, d = random.randint(1, n - 1), random.randint(1, n - 1)
        
        if gcd(a, n) == 1 and gcd(d, n) == 1:
            det = (a * d - b * c) % n
            if det != 0 and inver_mult(n, det) is not None:
                return [[a, b], [c, d]], det

def get_inverse_matrix(matrix, n, det):
    inv_det = inver_mult(n, det)
    a, b, c, d = matrix[0][0], matrix[0][1], matrix[1][0], matrix[1][1]
    return [[(d * inv_det) % n, (-b * inv_det) % n],
            [(-c * inv_det) % n, (a * inv_det) % n]]

try:
    n_input = int(input("Enter n: "))
    k_matrix, determinant = gen_hill(n_input)
    k_inv = get_inverse_matrix(k_matrix, n_input, determinant)
    
    print("\nMatrix K:")
    for row in k_matrix: print(row)
    print(f"Det: {determinant}")
    
    print("\nMatrix K^-1:")
    for row in k_inv: print(row)
except:
    print("Error")