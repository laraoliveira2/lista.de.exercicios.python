# O codigo vai pedir ao usuário quantas vezes quer exibir a mensagem
vezes = int(input("Quantas vezes deseja exibir a mensagem? "))

# O codigo vai pedir a mensagem que será exibida
mensagem = input("Digite a mensagem: ")

# usa um laço for para imprimir a mensagem repetidas vezes
for i in range(vezes):
    print(f"{i+1}: {mensagem}")