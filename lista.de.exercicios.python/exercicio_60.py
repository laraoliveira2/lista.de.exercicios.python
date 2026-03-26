# o codigo vai pedir todos os divisores do número digitado

# solicita um número ao usuário
num = int(input("Digite um número: "))

for i in range(1, num + 1):
    
    # Verifica se o numero i é divisor de numeros
    if num % i == 0:
        print(i)   