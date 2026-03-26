

# O codigo vai pedir para somar os números
soma = 0

# vai ser um loop infinito, até interromper
while True:
    # Solicita um número ao usuário
    num = float(input("Digite um número (0 para parar): "))
    
    # E vai verificar se o número digitado é 0
    if num == 0:
        break  
    
    soma += num


print("Soma dos números:", soma)