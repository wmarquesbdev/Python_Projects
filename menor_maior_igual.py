print('Sistema de verificação de número (Maior, Menor ou Igual)')
numero = float(input('Digite um número: '))

if numero > 10:
  situacao_numero = 'Maior que 10'
elif numero < 10:
  situacao_numero = 'Menor que 10'
else:
  situacao_numero = 'Igual a 10'
  
print(f'''
O número {numero:.1f} é {situacao_numero}   
''')