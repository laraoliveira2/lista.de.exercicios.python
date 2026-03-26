

# O codigo vai pedir para o usuário digitar a senha
senha_correta = "1234"

while True:
    # Solicita a senha ao usuário
    senha = input("Digite a senha: ")
    
    # E vai verifica se a senha está correta
    if senha == senha_correta:
        print("Acesso permitido!")
        break  
    else:
        print("A senha está incorreta, tente novamente.")