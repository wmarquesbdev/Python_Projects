def verificar_ano_bissexto():
  print('Sistema de Verificação de Ano Bissexto')
  
  ano = int(input('Digite o ano: '))
  
  if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    resultado = 'É um ano bissexto.'
  else:
    resultado = 'Não é um ano bissexto.'
    
  print(f'''
Ano informado: {ano}
Resultado: {resultado}     
''')
  
verificar_ano_bissexto()