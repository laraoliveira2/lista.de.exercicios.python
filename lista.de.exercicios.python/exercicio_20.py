# O codigo vai pedir para o usuário digitar a temperatura em Celsius
celsius = float(input("Digite a temperatura em °C: "))

# E vai converter Celsius para Fahrenheit
fahrenheit = (celsius * 9/5) + 32

# E vai exibir o resultado
print(f"{celsius}°C equivalem a {fahrenheit}°F")