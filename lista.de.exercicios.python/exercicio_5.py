# O codigo vai solicitar dois números ao usuário
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# E vai verificar se os dois números são pares
if num1 % 2 == 0 and num2 % 2 == 0:
    # % 2 == 0 significa que o número é par
    # "and" significa que os dois numeros precisam ser pares
    print("Os dois números são pares")
else:
    # caso pelo menos um não for par
    print("Ambos não são pares")
