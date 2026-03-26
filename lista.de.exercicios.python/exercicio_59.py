# O codigo vai solicitar um numero que seja maior que o segundo

while True:
    # vai solicar dois números ao usuário
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    
    # e Verifica se o primeiro número é maior que o segundo
    if num1 > num2:
        print("Condição atendida! O primeiro número é maior que o segundo.")
        break  
    else:
        print("O primeiro número não é maior. Tente novamente.")