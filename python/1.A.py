# Declaração de variáveis e entrada de dados
nome = input("Digite seu nome: ")
idade = int(input("Qual é sua idade? "))
cidade = input("Em qual cidade você mora? ")
certo = input("Você mora em {}, certo? (sim/não): ".format(cidade))

# Saídas formatadas
print("Seja Bem-Vindo(a) {}, prazer em te conhecer".format(nome))
print("Você tem {} anos e mora em {}, certo?".format(idade, cidade))
print("Você respondeu:", certo)
print("Perfeito!")
