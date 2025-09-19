soma = 0
quantidade = 0

numero = float(input("Digite um número: "))

while numero >= 0:
    soma += numero
    quantidade += 1
    numero = float(input("Digite um número: "))


if quantidade > 0:
    media = soma / quantidade
    print("Quantidade de números digitados:", quantidade)
    print("Média total:", media)
else:
    print("Nenhum número válido foi digitado.")
