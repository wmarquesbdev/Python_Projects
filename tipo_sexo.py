print('Verificação de sexo')
user_sex = input('Digite seu sexo: ').upper()

fem = ['F', 'FEMININO', 'MULHER', 'FEMEA']
mas = ['M', 'MASCULINO', 'HOMEM', 'MACHO']

if user_sex in fem:
  situation = 'Feminino'
elif user_sex in mas:
  situation = 'Masculino'
  
print(f'''
Sexo {situation}
''')