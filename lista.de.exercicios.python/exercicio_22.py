# O codigo vai pedir ao usuário digitar dois números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# E vai verificar se o primeiro número é maior que o segundo
if num1 > num2:
    print(f"O primeiro número ({num1}) é maior que o segundo ({num2})")
else:
    print(f"O primeiro número ({num1}) não é maior que o segundo ({num2})")