# Leia um valor e: verifique se eles está entre 0 e 100, caso o número esteja fora do intervalo,mostre na tela o valor.
valor = float(input("Digite um valor: "))

# Verifica se está fora do intervalo
if valor < 0 or valor > 100:
    print(f"O valor {valor} está fora do intervalo (0-100).")