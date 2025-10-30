def calcular_litros_refrigerante():
    print('Fábrica Gui-Cola - Cálculo de Litragem')
    
    qtd_lata_350ml = int(input('Qtd de latas (350ml): '))
    qtd_garrafa_600ml = int(input('Qtd de garrafas (600ml): '))
    qtd_garrafa_2l = int(input('Qtd de garrafas (2L): '))
    
    total_ml = (qtd_lata_350ml * 350) + (qtd_garrafa_600ml * 600) + (qtd_garrafa_2l * 2000)
    
    total_litros = total_ml / 1000
    
    print(f'\nTotal de litros comprados: {total_litros:.2f} L')

calcular_litros_refrigerante()