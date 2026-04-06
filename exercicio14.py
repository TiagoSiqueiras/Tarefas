#  Leia um valor e: Converta para inteiro; Se for múltiplo de 3 → “Múltiplo de 3”; Senão → “Não é múltiplo”.
valor = int(float(input("Digite um valor: ")))

# verifica se é multiplo
if valor % 3 == 0:
    print("Múltiplo de 3")
else:
    print("Não é múltiplo")