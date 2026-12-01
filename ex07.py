
################################################################
# Descrição: Elaborar um programa que leia um vetor A com 20
# elementos inteiros. Construir um vetor B onde cada elemento
# seja o somatório de 1 até o valor correspondente de A.
# Apresentar os elementos do vetor B.
# Parâmetros de entrada: 20 números inteiros.
# Valores de saída: Elementos do vetor B.
# Autor: Miguel Pietro
################################################################

A = []
B = []

for i in range(20):
    valor = int(input(f"Digite o {i+1}º número: "))
    A.append(valor)

for i in range(20):
    soma = 0

    for j in range(1, A[i] + 1):
        soma += j

    B.append(soma)

print("\nElementos da matriz B:")

for valor in B:
    print(valor)
