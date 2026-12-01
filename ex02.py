################################################################
# Descrição: Calcular o total de grãos de trigo em um tabuleiro de xadrez.
# Parâmetros de entrada: Nenhum.
# Valores de saída: Total de grãos nos 64 quadros.
# Autor: Miguel Pietro
################################################################

graos = 1
total = 0

for i in range(1, 65):
    total = total + graos
    print("Quadro", i , "- Grãos:", graos)
    graos = graos * 2

print("Total de grãos:", total)