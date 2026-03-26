# O código vai pedir para repetir 5 vezes os números
maior = None

for i in range(5):
    # Solicita um número ao usuário
    num = float(input(f"Digite o {i+1}º número: "))
    
    # E vai Verificar se é o primeiro número ou se é maior que o atual maior
    if maior is None or num > maior:
        maior = num  

# E vai mostrar o resultado final
print("Maior número:", maior)