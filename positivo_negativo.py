print('Verificação de número Positivo ou Negativo')
number = float(input('Digite um número: '))

if number >= 0:
  situacao = 'Positivo'
else:
  situacao = 'Negativo'
  
print(f'''
O número {number} é: {situacao}
''')