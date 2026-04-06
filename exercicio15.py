# Leia um número e: Se estiver entre 10 e 20 → “Dentro”; Caso contrário → “Fora”.
numero = float(input("Digite um número: "))

# verifica o intervalo
if numero >= 10 and numero <= 20:
    print("Dentro")
else:
    print("Fora")