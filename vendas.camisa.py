def calcular_venda_camisetas():
    print('Sistema de Venda - Fábrica de Camisetas')
    
    qtd_p = int(input('Digite a quantidade de camisetas P: '))
    qtd_m = int(input('Digite a quantidade de camisetas M: '))
    qtd_g = int(input('Digite a quantidade de camisetas G: '))
    
    total_p = qtd_p * 10.00
    total_m = qtd_m * 12.00
    total_g = qtd_g * 15.00
    
    valor_total = total_p + total_m + total_g
    
    print(f'''
Camisetas P ({qtd_p} x R$10.00): R$ {total_p}
Camisetas M ({qtd_m} x R$12.00): R$ {total_m}
Camisetas G ({qtd_g} x R$15.00): R$ {total_g}

Valor Total da Compra: R$ {valor_total}
''')

calcular_venda_camisetas()