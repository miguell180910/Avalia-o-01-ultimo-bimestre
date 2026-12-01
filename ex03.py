################################################################
# Descrição: Ler valores positivos e apresentar soma, média e quantidade.
# Parâmetros de entrada: Valores numéricos digitados pelo usuário.
# Valores de saída: Soma, média e quantidade de valores lidos.
# Autor: Miguel Pietro
################################################################

soma = 0
quantidade = 0

valor = float(input("Digite um valor (negativo para parar): "))

while valor >= 0:
    soma = soma + valor
    quantidade = quantidade + 1

    valor = float(input("Digite outro valor (negativo para parar): "))

if quantidade > 0:
    media = soma / quantidade

    print("Soma:", soma)
    print("Média:", media)
    print("Quantidade:", quantidade)
else:
    print("Nenhum valor positivo foi informado.")