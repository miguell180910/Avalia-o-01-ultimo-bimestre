################################################################
# Descrição: Calcular o quociente inteiro de uma divisão usando repetição.
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente inteiro da divisão.
# Autor: Miguel Pietro
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Não é possível dividir por zero.")

else:
    a = abs(dividendo)
    b = abs(divisor)
    quociente = 0

    while a >= b:
        a = a - b
        quociente = quociente + 1

    if (dividendo < 0 and divisor > 0) or (dividendo > 0 and divisor < 0):
        quociente = -quociente

    print("Quociente inteiro:", quociente)