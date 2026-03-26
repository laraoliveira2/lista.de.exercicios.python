

# O codigo vai solicitar um numero e vai ficar rodando até encontrar um numero negativo.Loop infinito
while True:
    # Solicita um número ao usuário
    num = float(input("Digite um número ( e um numero negativo para parar): "))
    
    # E vai verificar se o número é negativo
    if num < 0:
        print("Número negativo foi digitado. Encerrado o programa.")
        break  
    
    