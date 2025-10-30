def calcular_pedido_burgao():
    print('Lanchonete Burgão - Pedido')
    
    cod_sanduiche = int(input('Digite o código do sanduíche: '))
    cod_bebida = int(input('Digite o código da bebida: '))
    
    preco_sanduiche = 0.0
    preco_bebida = 0.0
    
    if cod_sanduiche == 100:
        preco_sanduiche = 11.20
    elif cod_sanduiche == 101:
        preco_sanduiche = 8.30
    elif cod_sanduiche == 102:
        preco_sanduiche = 11.50
    elif cod_sanduiche == 103:
        preco_sanduiche = 16.20
        
    if cod_bebida == 201:
        preco_bebida = 6.00
    elif cod_bebida == 202:
        preco_bebida = 7.50
    elif cod_bebida == 203:
        preco_bebida = 4.70
        
    valor_total = preco_sanduiche + preco_bebida
    
    print(f'\nValor a pagar: R$ {valor_total:.2f}')
    
calcular_pedido_burgao()