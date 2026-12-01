
################################################################
# Descrição: Apresentar as potências de base 3, com expoentes de 0 a 15.
# Parâmetros de entrada: Nenhum.
# Valores de saída: Potências de 3, do expoente 0 até 15.
# Autor: Miguel Pietro
################################################################

resultado = 1

for i in range(16):
    print("3 elevado a", i, "=", resultado)
    resultado = resultado * 3