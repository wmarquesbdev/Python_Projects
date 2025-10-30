def calcular_valor_pagamento():
    print('Cálculo de Pagamento')
    
    preco_normal = float(input('Digite o preço normal (R$): '))
    print('1 - À vista (dinheiro/pix) - 10% off')
    print('2 - À vista (crédito) - 5% off')
    print('3 - Em 2x - Preço normal')
    print('4 - Em 3x - 10% de juros')
    condicao = int(input('Escolha a condição de pagamento: '))
    
    if condicao == 1:
        valor_final = preco_normal * 0.90
    elif condicao == 2:
        valor_final = preco_normal * 0.95
    elif condicao == 3:
        valor_final = preco_normal
    elif condicao == 4:
        valor_final = preco_normal * 1.10
    else:
        valor_final = 0.0
        print('Condição inválida.')

    if valor_final > 0:
        print(f'\nValor a ser pago: R$ {valor_final:.2f}')

calcular_valor_pagamento()