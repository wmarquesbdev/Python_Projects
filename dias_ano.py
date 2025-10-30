def calcular_dias_passados():
    print('Calculadora de Dias do Ano')
    
    dia = int(input('Digite o dia: '))
    mes = int(input('Digite o mês: '))
    
    dias_meses_passados = (mes - 1) * 30
    total_dias = dias_meses_passados + dia
    
    print(f'\nTotal de dias passados desde o início do ano: {total_dias}')

calcular_dias_passados()