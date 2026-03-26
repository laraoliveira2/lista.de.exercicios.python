# O codigo vai solicitar qual a operação matemática
operacao = input("Digite a operação (+, -, *, /): ")

# Vai solicitar dois números
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Vai verificar qual operação foi escolhida
if operacao == "+":
    # Vai somar os números
    resultado = num1 + num2
    print("Resultado:", resultado)

elif operacao == "-":
    # Vai subtrair os números
    resultado = num1 - num2
    print("Resultado:", resultado)

elif operacao == "*":
    # Vai multiplicar os números
    resultado = num1 * num2
    print("Resultado:", resultado)

elif operacao == "/":
    # Vai verificar se o segundo número é zero (Pois não pode dividir por zero)
    if num2 != 0:
        resultado = num1 / num2
        print("Resultado:", resultado)
    else:
        print("Erro: divisão por zero")

else:
    # Se a operação for inválida
    print("Operação inválida")