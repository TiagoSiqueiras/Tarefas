# Leia um numero e informe se ele é impar ou par
numero = int(input("Digite um numero inteiro: "))

# Verifica se o resto da divisão por 2 é zero
if numero % 2 == 0:
    print(f"O número {numero} é par")
else:
    print(f"O número {numero} é ímpar")