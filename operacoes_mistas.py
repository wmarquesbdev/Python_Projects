def calcular_operacoes_numeros():
    print('Sistema de Operações Mistas')
    
    n_int_1 = int(input('Digite o 1º número inteiro: '))
    n_int_2 = int(input('Digite o 2º número inteiro: '))
    n_real = float(input('Digite o 1º número real: '))
    
    calc_a = (2 * n_int_1) * (n_int_2 / 2)
    calc_b = (3 * n_int_1) + n_real
    calc_c = n_real ** 3
    
    print(f'''
Números Fornecidos: {n_int_1}, {n_int_2}, e {n_real}

a) O produto do dobro do primeiro com metade do segundo: {calc_a}
b) A soma do triplo do primeiro com o terceiro: {calc_b}
c) O terceiro elevado ao cubo: {calc_c}
''')

calcular_operacoes_numeros()