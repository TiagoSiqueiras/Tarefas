# Leia um número e: Se for maior que 100 → mostre metade; Senão → mostre o dobro.
numero = float(input("Digite um número: "))

#  mostra o resultado
if numero > 100:
    resultado = numero / 2
    print(f"O número é maior que 100. A metade é: {resultado}")
else:
    resultado = numero * 2
    print(f"O número é 100 ou menor. O dobro é: {resultado}")