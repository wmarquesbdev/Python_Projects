def calcular_lista_compras():
    print('Controle de Estoque - Lanchonete GostoSoft')
    
    qtd_sanduiches = int(input('Digite a quantidade de sanduíches: '))
    
    total_queijo = (100 * qtd_sanduiches) / 1000
    total_presunto = (50 * qtd_sanduiches) / 1000
    total_carne = (100 * qtd_sanduiches) / 1000
    
    print(f'''
Para {qtd_sanduiches} sanduíches, comprar:

Queijo: {total_queijo} kg
Presunto: {total_presunto} kg
Carne: {total_carne} kg
''')

calcular_lista_compras()