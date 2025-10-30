def classificar_triangulo():
  print('Sistema de Classificação de Triângulos')
  
  lado1 = float(input('Digite o valor do primeiro lado: '))
  lado2 = float(input('Digite o valor do segundo lado: '))
  lado3 = float(input('Digite o valor do terceiro lado: '))
  
  if (lado1 + lado2 > lado3) and \
      (lado1 + lado3 > lado2) and \
      (lado2 + lado3 > lado1):
    
    if lado1 == lado2 and lado2 == lado3:
      resultado = "Triângulo equilátero"
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
      resultado = 'Triângulo isósceles'  
    else:
      resultado = 'Triângulo escaleno'
  
  else:
    resultado = 'Os lado não formam um triângulo.'
    
  print(f'''
Lado 1: {lado1}
Lado 2: {lado2}
Lado 3: {lado3}

Diagnóstico: {resultado}
''')
  
classificar_triangulo()