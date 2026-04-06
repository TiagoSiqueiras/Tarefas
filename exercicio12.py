# Leia dois números e: Mostre a soma; Mostre qual é maior ou se são iguais
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

soma = num1 + num2
print(f"\nA soma dos números é: {soma}")

# 2. Mostra qual é maior ou se são iguais
if num1 > num2:
    print(f"O maior número é: {num1}")
elif num2 > num1:
    print(f"O maior número é: {num2}")
else:
    print("Os números são iguais.")