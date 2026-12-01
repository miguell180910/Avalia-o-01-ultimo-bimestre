################################################################
# Descrição: Ler 20 temperaturas e apresentar menor, maior e média.
# Parâmetros de entrada: 20 valores reais de temperatura.
# Valores de saída: Menor, maior e média das temperaturas.
# Autor: Miguel Pietro
################################################################

temperaturas = []

for i in range(20):
    temperatura = float(input("Digite a temperatura: "))
    temperaturas.append(temperatura)

menor = temperaturas[0]
maior = temperaturas[0]
soma = 0

for temperatura in temperaturas:

    if temperatura < menor:
        menor = temperatura

    if temperatura > maior:
        maior = temperatura

    soma = soma + temperatura

media = soma / 20

print("Menor temperatura:", menor)
print("Maior temperatura:", maior)
print("Média:", media)