# O codigo vai pedir para o usuário digitar três números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

# E vai verificar se todos os números são iguais
if num1 == num2 and num2 == num3:
    print("Os três números são iguais")
else:
    print("Os números não são todos iguais")