def calcular_multa_pesca():
    print('Controle de Pesca')
    
    peso_peixes = float(input('Digite o peso total de peixes (kg): '))
    
    limite_kg = 50.0
    valor_multa_kg = 4.00
    
    if peso_peixes > limite_kg:
        excesso = peso_peixes - limite_kg
        multa = excesso * valor_multa_kg
    else:
        excesso = 0.0
        multa = 0.0
        
    print(f'''
Limite de Peso: {limite_kg} kg
Peso Total: {peso_peixes} kg

Excesso de Peso: {excesso} kg
Valor da Multa: R$ {multa}
''')

calcular_multa_pesca()