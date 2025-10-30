def gerar_tabuada_limitada():
    print('Gerador de Tabuada (1 a 10)')
    
    num = int(input('Deseja ver a tabuada de qual número? (1-10): '))
    
    if 1 <= num <= 10:
        print(f'\nTabuada de {num}:')
        for i in range(1, 11):
            print(f'{num} X {i} = {num * i}')
    else:
        print('\nErro: O número deve estar entre 1 e 10.')

gerar_tabuada_limitada()