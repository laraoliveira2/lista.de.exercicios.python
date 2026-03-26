

# O codigo vai criar uma lista com 3 nomes e vai exibir a lista completa no final
nomes = []

# solicita 3 nomes
for i in range(3):
    nome = input(f"Digite o {i+1}º nome: ")
    
    # criar o nome da lista
    nomes.append(nome)

# E mostrar a lista completa
print("Lista de nomes:", nomes)