import random
import math

def inv(n, a):
    a0, b0 = n, a
    while b0 != 0:
        a0, b0 = b0, a0 % b0
    return a0 == 1 

def gen_hill(n):
    while True:
        a = random.randint(0, n - 1)
        b = random.randint(0, n - 1)
        c = random.randint(0, n - 1)
        d = random.randint(0, n - 1)

        det = (a * d - b * c) % n

    
        if det != 0 and inv(n, det):
            return [[a, b], [c, d]], det
        

try: 
    n_input = int(input("Introduce a value for n: "))

    if n_input < 2:
        print("n has to be greater than or equal to 2.")
    else:
    
        matrix, det = gen_hill(n_input)
        
        print(f"\nGenerated Hill Cipher Matrix (n={n_input})")
        for row in matrix:
            print(row)
        
        print(f"\nCalculated Determinant: {det}")

except ValueError:
    print("Please introduce only integer numbers.")