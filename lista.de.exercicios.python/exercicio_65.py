

# O codigo vai criar uma lista para inserir os números
numeros = []

# primeiro vai pedir 5 números ao usuário
for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    
    
    numeros.append(num)

# E codigo vai iniciar com o primeiro número maior e depois o menor 
maior = numeros[0]
menor = numeros[0]

# e vai passar por cada um na lista até encontrar o maior e o menor
for numero in numeros:
    if numero > maior:
        maior = numero 
    
    if numero < menor:
        menor = numero  

# Vai mostrar os resultados
print("Maior número:", maior)
print("Menor número:", menor)