# O codigo vai solicitar dois números ao usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Vai calcular a soma dos números
soma = num1 + num2

# E vai verificar se a soma é maior que 100
if soma > 100:
    print(f"A soma dos números ({soma}) é maior que 100")
else:
    print(f"A soma dos números ({soma}) não é maior que 100")