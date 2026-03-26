# O codigo vai pedir para o usuário digitar um número inteiro positivo
numero = int(input("Digite um número inteiro positivo: "))

# E vai verificar se o número é válido
if numero > 0:
    # percorre de 1 até o número digitado
    for i in range(1, numero + 1):
        print(i)
else:
    print("Número inválido")