# Leia idade e: Mostre: Menor de idade (<18); Adulto (18 a 59); Idoso (60+).
idade = int(input("Digite a sua idade: "))

# verificação das idades
if idade < 18:
    print("Menor de idade")
elif idade <= 59:
    # Como o primeiro 'if' já descartou menores de 18, 
    # aqui só entram pessoas entre 18 e 59.
    print("Adulto")
else:
    # Se não é menor que 18 nem menor/igual a 59, só pode ser 60 ou mais.
    print("Idoso")