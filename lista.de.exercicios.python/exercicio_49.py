# O codigo vai começar a contar a partir do 0
contador = 0

# E vai repetir até 7 números
for i in range(7):
    num = float(input(f"Digite o {i+1}º número: "))
    
    # Vai Verificar se o número é maior que 10
    if num > 10:
        contador += 1  

# E Mostra quantos números são maiores que 10
print("Quantidade de números maiores que 10:", contador)