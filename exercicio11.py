# Leia um número e: Se for par e positivo → “Par positivo”; Se for par e negativo → “Par negativo”; Caso contrário → “Ímpar
numero = int(input("Digite um número: "))

# Verifica se o número é par ou ímpar e se é positivo ou negativo
if numero % 2 == 0:
    if numero > 0:
        print("Par positivo")
    elif numero < 0:
        print("Par negativo")
else:
    print("Ímpar")