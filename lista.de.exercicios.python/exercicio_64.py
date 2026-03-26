numeros = []

# O codigo vai solicitar 5 números ao usuário e vai exibir o maior e o menor
for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

# Para encontrar o maior e o menor número
maior = max(numeros)
menor = min(numeros)


print("Maior número:", maior)
print("Menor número:", menor)