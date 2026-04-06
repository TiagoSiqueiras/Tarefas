# leia um numero e informe: "dentro do intervalo", se estiver entre 0 e 10, e fora do intervalo caso contrario
n = float(input("Digite um número: "))

# Verifica se o numero está dentro do intervalo
if 0 <= n <= 10:
    print("dentro do intervalo")
else:
    print("fora do intervalo")