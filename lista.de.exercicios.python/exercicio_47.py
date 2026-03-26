# O codigo vai pedir um número para o usuário
num = int(input("Digite um número para ver a tabuada: "))

# Vai ser um loop de 1 até 10
for i in range(1, 11):
    # Mostrar a multiplicação
    print(f"{num} x {i} = {num * i}")