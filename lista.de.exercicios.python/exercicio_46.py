# O codigo vai pedir para somar os números
soma = 0

# E vai ler 10 números e vai somar cada numero digitado
for i in range(10):
    num = float(input(f"Digite o {i+1}º número: "))
    soma += num  

# calculo e mostrar a média dos números digitados
media = soma / 10


print("Média:", media)
