area_total = 0
continuar = 'SIM'

while continuar !='NÂO' and continuar !='NAO':
    nome =str ( input('Digite o nome do comodo que deseja: '))
    largura = float(input(f'Digite a largura do(a) {nome}:  '))
    comprimento = float(input(f'Digite o comprimento do(a) {nome}: '))


    area = largura*comprimento
    area_total = area_total +area

    print("Área do", nome, ":", area, "m²")
    continuar = input("Deseja continuar? (SIM/NÃO): ").strip().upper()
print("Área total da residência:", area_total, "m²")