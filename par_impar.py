print('Verificação de número Par ou Ímpar')
number = float(input('Digite um número: '))

if number % 2 == 0:
  situation = 'Par'
else:
  situation= 'Ímpar'
  
print(f'''
O número {number} é: {situation}
''')