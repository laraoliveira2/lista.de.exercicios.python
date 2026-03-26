# O codigo vai pedir para o usuário digitar dois números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# E vai calcular a multiplicação
resultado = num1 * num2

# E vai verificar se o resultado é igual a 20
if resultado == 20:
    print(f"A multiplicação de {num1} x {num2} é igual a 20")
else:
    print(f"A multiplicação de {num1} x {num2} não é igual a 20 (resultado: {resultado})")