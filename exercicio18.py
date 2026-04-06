# Leia um número e: Mostre se ele é par positivo, par negativo, impar positivo, impar negativo ou neutro.
numero = int(input("Digite um número: "))

# verifica se é neutro
if numero == 0:
    print("Neutro")

# verifica se são pares (negativo ou positivo)
elif numero % 2 == 0:
    if numero > 0:
        print("Par positivo")
    else:
        print("Par negativo")

# verifica se são ímpares (negativo ou positivo)
else:
    if numero > 0:
        print("Ímpar positivo")
    else:
        print("Ímpar negativo")