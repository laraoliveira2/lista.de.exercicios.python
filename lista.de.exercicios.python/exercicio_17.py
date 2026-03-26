# O codigo vai pedir dois números ao usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# E vai realizar as operações matemáticas
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2  

#  Vai verificar se o segundo número não é zero antes de dividir, pois não é possível dividir por zero
if num2 != 0:
    divisao = num1 / num2
else:
    divisao = None  

# Vai mostrar os resultados
print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")
if divisao is not None:
    print(f"Divisão: {divisao}")
else:
    print("Divisão: não é possível dividir por zero")