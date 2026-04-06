# Leia dois números e: Verifique se são iguais ou diferentes. Sendo diferentes mostre a diferença entre eles.
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# verifica se os números são iguais ou diferentes
if num1 == num2:
    print("Os números são iguais.")
else:
    # Calcula a diferença entre eles
    diferenca = abs(num1 - num2)
    print(f"Os números são diferentes.")
    print(f"A diferença entre eles é: {diferenca}")