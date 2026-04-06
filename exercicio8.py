# eia um numero, se for positivo, mostre a raiz aproximada (use ** 0.5): caso contrario, informe numero invalido
n = float(input("Digite um número: "))

# Verifica se o número é positivo
if n >= 0:
    raiz = n ** 0.5
    print(f"A raiz aproximada de {n} é {raiz:.2f}")
else:
    print("Número inválido. digite um numero positivo.")