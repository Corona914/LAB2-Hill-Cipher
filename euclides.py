def inver_mult(n, a):
    a0 = n
    b0 = a
    t0 = 0
    t = 1

    q = a0 // b0
    r = a0 - q * b0 

    while r > 0:
        temp = (t0 - q * t) % n
        t0 = t 
        t = temp
        
        a0 = b0
        b0 = r 
        q = a0 // b0
        r = a0 - q * b0
    
    if b0 != 1:
        return None 
    else: 
        return t % n 

print(" Multiplicative inverse (n, a)")

try:
    n_input = int(input("Introduce a value for n: "))
    a_input = int(input("Introduce a value for a: "))

    if n_input < 2: 
        print("Error: n has to be greater than or equal to 2.")
    else:
        resultado = inver_mult(n_input, a_input)

        if resultado is None:
            print(f"\nResult: {a_input} has no inverse mod {n_input}.")
        else:
            print(f"\nResult: The inverse of {a_input} mod {n_input} is: {resultado}")
            print(f"({a_input} * {resultado}) % {n_input} = {(a_input * resultado) % n_input}")

except ValueError:
    print("Introduce only integer numbers.")