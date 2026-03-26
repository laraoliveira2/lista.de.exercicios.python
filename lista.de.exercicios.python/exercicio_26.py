# O codigo vai pedir dois números ao usuário
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# E vai verificar se ambos os números são múltiplos de 5
if num1 % 5 == 0 and num2 % 5 == 0:
    print(f"Os números {num1} e {num2} são múltiplos de 5")
else:
    print(f"Nenhum dos números {num1} e {num2} são múltiplos de 5")