import random
import os 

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
        

def get_invmatrix(matrix, n):

    a,b = matrix[0][0], matrix[0][1]
    c,d = matrix[1][0], matrix[1][1]

    det = (a *d - b*c) % n
    inv_det = inver_mult(n, det)

    if inv_det is None:
        return None
    
    inv_matrix = [
        [(d * inv_det) % n, (-b * inv_det) % n],
        [(-c * inv_det) % n , (a * inv_det) % n]
    ]

    return inv_matrix



def text_process(text, key, n):
    chars_valids = [ord(char) - 32 for char in text if 32 <= ord(char)<= 126]

    if len(chars_valids) % 2 != 0:
        chars_valids.append(0)

    index_processed = [] 
    for i in range (0, len(chars_valids), 2):

        p1,p2 = chars_valids[i], chars_valids[i+1]
        c1 = (key[0][0] * p1 + key[0][1] * p2) % n
        c2 = (key[1][0] * p1 + key[1][1] * p2) % n
        index_processed.append(c1)
        index_processed.append(c2)  
    
    result = []
    idx = 0

    for char in text:
        if 32 <= ord(char) <= 126:
            result.append(chr(index_processed[idx] + 32 ))
            idx += 1
        else:
            result.append(char)

    
    while idx < len(index_processed):
        result.append(chr(index_processed[idx] + 32))
        idx += 1    

    return "".join(result)

def main():
    n = 95
    print("HILL CIPHER ")
    mode = input("(G)enerar llaves, (C)ifrar, (D)ecifrar: ").upper()


    if mode == 'G': 
        matrix , det = gen_hill(n)
        print(f"\nMatriz generada (n={n}):")
        for row in matrix:
            print(row)
        print(f"\nDeterminante calculado: {det}")


    elif mode in ['C', 'D']:
            file_in = input("Introduce el nombre del archivo de ENTRADA : ")
            file_out = input("Introduce el nombre del archivo de SALIDA : ")
            
            try:
            
                k_input = input("Introduce los 4 valores de la llave K separados por espacio: ").split()
                if len(k_input) != 4:
                    print("Error: Una matriz 2x2 requiere exactamente 4 números.")
                    return
                
                # Construcción de la matriz 
                K = [
                    [int(k_input[0]), int(k_input[1])],
                    [int(k_input[2]), int(k_input[3])]
                ]

                if not os.path.exists(file_in):
                    print(f"Error: El archivo '{file_in}' no existe.")
                    return

                with open(file_in, 'r', encoding='utf-8') as f:
                    content = f.read()

                if mode == 'C':
                    result_text = text_process(content, K, n)
                    print(f"\nProceso terminado. Archivo cifrado guardado como: {file_out}")
                
                else: 

                    K_inv = get_invmatrix(K, n)
                    if K_inv is None:
                        print("Error: La llave ingresada no tiene inversa modular y no puede descifrar.")
                        return
                    
                    
                    print("\nMatriz inversa K^-1 mod n calculada:")
                    for row in K_inv:
                        print(row)
                    
                
                    result_text = text_process(content, K_inv, n)
                    print(f"\nProceso terminado. Archivo recuperado guardado como: {file_out}")

                with open(file_out, 'w', encoding='utf-8') as f:
                    f.write(result_text)

            except ValueError:
                print("Error: Ingresa únicamente números enteros para la llave.")
            except Exception as e:
                print(f"Error inesperado: {e}")


if __name__ == "__main__":
    main()