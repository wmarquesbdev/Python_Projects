def calcular_preco_combustivel():
    print('Calculadora de Combustível')
    
    litros = float(input('Litros vendidos: '))
    tipo = input('Tipo (A-Álcool, G-Gasolina): ').upper()
    
    if tipo == 'A':
        preco_litro = 1.90
        if litros <= 20:
            desconto = 0.03
        else:
            desconto = 0.05
    elif tipo == 'G':
        preco_litro = 2.50
        if litros <= 20:
            desconto = 0.04
        else:
            desconto = 0.06
    else:
        print('Tipo de combustível inválido.')
        return

    preco_bruto = litros * preco_litro
    valor_desconto = preco_bruto * desconto
    valor_final = preco_bruto - valor_desconto
    
    print(f'\nValor a ser pago: R$ {valor_final:.2f}')

calcular_preco_combustivel()