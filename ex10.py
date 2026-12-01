
################################################################
# Descrição: Ler uma matriz A com 10 elementos inteiros.
# Apresentar o total de elementos ímpares e o percentual
# de números ímpares em relação ao total de elementos.
# Parâmetros de entrada: 10 números inteiros.
# Valores de saída: Quantidade e percentual de ímpares.
# Autor: Miguel Pietro
################################################################

A = []
quantidade_impares = 0

for i in range(10):
    valor = int(input(f"Digite o {i+1}º número: "))
    A.append(valor)

for valor in A:
    if valor % 2 != 0:
        quantidade_impares += 1

percentual = (quantidade_impares / 10) * 100

print("\nQuantidade de números ímpares:", quantidade_impares)
print("Percentual de números ímpares:", percentual, "%")
