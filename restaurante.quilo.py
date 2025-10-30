def calcular_preco_quilo():
    print('Restaurante Quilo Sabor')
    
    peso_prato_kg = float(input('Digite o peso do prato (em quilos): '))
    
    preco_final = peso_prato_kg * 59.00
    
    print(f'\nValor a pagar: R$ {preco_final:.2f}')

calcular_preco_quilo()