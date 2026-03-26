
# O codigo vai criar uma lista para armazenar os números e depois somar todos
numeros = []

# solicita 5 números ao usuário
for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    
    # onde os números vai ficar na lista
    numeros.append(num)


soma = 0

# Passa por cada número da lista para depois somar os valores
for numero in numeros:
    soma += numero

# mostra o resultado da soma
print("Soma dos números:", soma)