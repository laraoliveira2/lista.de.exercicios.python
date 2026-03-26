

# O codigo vai solicitar um número  que vai ser o número secreto entre 1 e 10
numero_secreto = 4

# O codigo vai repetir até o usuário acertar
while True:
    
    palpite = int(input("Adivinhe o número (entre 1 e 10): "))
    
    # Mostra se acertou ou não
    if palpite == numero_secreto:
        print("Parabéns! Você o numero correto é 4!")
        break  
    else:
        print("Errou! Tente novamente.")