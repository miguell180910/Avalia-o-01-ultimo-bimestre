
################################################################
# Descrição: Ler duas matrizes A e B com 12 elementos cada.
# A deve aceitar apenas valores divisíveis por 2 ou 3.
# B deve aceitar apenas valores que não sejam múltiplos de 5.
# Construir uma matriz C com a junção de A e B.
# Parâmetros de entrada: 12 números para A e 12 para B.
# Valores de saída: Matriz C com 24 elementos.
# Autor: Miguel Pietro
################################################################

A = []
B = []
C = []

print("Digite os valores da matriz A:")

for i in range(12):
    valor = int(input(f"Digite o {i+1}º número: "))

    while valor % 2 != 0 and valor % 3 != 0:
        print("Valor inválido! Digite um número divisível por 2 ou 3.")
        valor = int(input("Digite novamente: "))

    A.append(valor)

print("\nDigite os valores da matriz B:")

for i in range(12):
    valor = int(input(f"Digite o {i+1}º número: "))

    while valor % 5 == 0:
        print("Valor inválido! Não pode ser múltiplo de 5.")
        valor = int(input("Digite novamente: "))

    B.append(valor)

C = A + B

print("\nElementos da matriz C:")

for valor in C:
    print(valor)
