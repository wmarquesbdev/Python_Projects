def calcular_tabuada():
    print('Cálculo de Tabuada')
    
    num = int(input('Digite um número para ver a tabuada: '))
    
    print(f'\n--- Tabuada do {num} ---')
    for i in range(1, 11):
        print(f'{num} x {i} = {num * i}')

calcular_tabuada()