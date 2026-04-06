# leia dois numeros e exiba qual é o maior
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# mostra qual é maior
if num1 > num2:
    print(f"o primeiro numero ({num1}) é o maior")
elif num2 > num1:
    print(f"o segundo numero ({num2}) é o maior")
else:
    print("Os dois números são iguais.")