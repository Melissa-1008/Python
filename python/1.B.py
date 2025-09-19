
numero = int(input("Digite um número: "))
segundoNumero = int(input("Digite outro número: "))
terceiroNumero = int(input("Digite mais um número: "))

soma = numero + segundoNumero + terceiroNumero
print(f"A soma do {numero} + {segundoNumero} + {terceiroNumero} é igual a {soma}")

produto = numero * segundoNumero * terceiroNumero
print(f"O produto de {numero} vezes {segundoNumero} vezes {terceiroNumero} é igual a {produto}")

if numero > segundoNumero and numero > terceiroNumero:
    print(f"{numero} é o maior número")
elif segundoNumero > numero and segundoNumero > terceiroNumero:
    print(f"{segundoNumero} é o maior número")
elif terceiroNumero > numero and terceiroNumero > segundoNumero:
    print(f"{terceiroNumero} é o maior número")
else:
    print("Os números são iguais ou há empate!")

if numero < segundoNumero and numero < terceiroNumero:
    print(f"{numero} é o menor número")
elif segundoNumero < numero and segundoNumero < terceiroNumero:
    print(f"{segundoNumero} é o menor número")
elif terceiroNumero < numero and terceiroNumero < segundoNumero:
    print(f"{terceiroNumero} é o menor número")
else:
    print("Os números são iguais ou há empate!")
