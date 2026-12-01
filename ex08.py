
################################################################
# Descrição: Ler 15 elementos reais para uma matriz A.
# Se o índice for par, dividir o elemento por 2.
# Caso contrário, multiplicar o elemento por 1.5.
# Parâmetros de entrada: 15 números reais.
# Valores de saída: Elementos da matriz B.
# Autor: Miguel Pietro
################################################################

A = []
B = []

for i in range(15):
    valor = float(input(f"Digite o {i+1}º número: "))
    A.append(valor)

for i in range(15):
    if i % 2 == 0:
        B.append(A[i] / 2)
    else:
        B.append(A[i] * 1.5)

print("\nElementos da matriz B:")

for valor in B:
    print(valor)
