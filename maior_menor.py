print('Verificação de número Maior e Menor')

number1 = float(input('Digite o 1° número: '))
number2 = float(input('Digite o 2° número: '))
number3 = float(input('Digite o 3° número: '))

number = [number1, number2, number3]

bigger = max(number)
smaller = min(number)

print(f'''
Números: {number}
Maior: {bigger}
Menor: {smaller}   
''')