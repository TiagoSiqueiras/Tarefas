# Leia um valor e: Mostre o tipo; Se for numérico (após conversão) → mostre o quadrado
entrada = input("Digite algo: ")

# mostra o tipo inicial (sempre vai ser str)
print(f"O tipo original da entrada é: {type(entrada)}")

# tenta converter para numero(o float aceita numeros decimais e inteiros)
try:
    valor_numerico = float(entrada)
    
    quadrado = valor_numerico ** 2
    print(f"É um valor numérico! O quadrado de {valor_numerico} é: {quadrado}")

except ValueError:
    print("Não é um valor numérico (não foi possível a conversão).")