def calcular_peso_ideal():
    print('Calculadora de Peso Ideal')
    
    altura = float(input('Digite sua altura (ex: 1.75): '))
    sexo = input('Digite seu sexo (M/F): ').upper()
    
    if sexo == 'M':
        peso_ideal = (72.7 * altura) - 58
        formula = "Para homens: (72.7 * h) - 58"
    elif sexo == 'F':
        peso_ideal = (62.1 * altura) - 44.7
        formula = "Para mulheres: (62.1 * h) - 44.7"
    else:
        peso_ideal = 0
        formula = "Sexo inválido."

    print(f'''
Altura informada: {altura} m
Sexo informado: {sexo}

Fórmula aplicada: {formula}
Peso Ideal: {peso_ideal} kg
''')

calcular_peso_ideal()