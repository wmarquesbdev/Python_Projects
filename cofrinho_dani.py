def calcular_cofrinho():
    print('Cofrinho da Dani')
    
    qtd_1c = int(input('Moedas de R$ 0,01: '))
    qtd_5c = int(input('Moedas de R$ 0,05: '))
    qtd_10c = int(input('Moedas de R$ 0,10: '))
    qtd_25c = int(input('Moedas de R$ 0,25: '))
    qtd_50c = int(input('Moedas de R$ 0,50: '))
    qtd_1r = int(input('Moedas de R$ 1,00: '))
    
    total = (qtd_1c * 0.01) + (qtd_5c * 0.05) + (qtd_10c * 0.10)
    total += (qtd_25c * 0.25) + (qtd_50c * 0.50) + (qtd_1r * 1.00)
    
    print(f'\nTotal economizado: R$ {total:.2f}')

calcular_cofrinho()