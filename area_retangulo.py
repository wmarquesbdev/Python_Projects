def calcular_area_retangulo():
  print('Calculo da área de um retângulo')

  base = float(input('Digite a base do retângulo: '))
  altura = float(input('Digite a altura do retângulo: '))
  
  area = base * altura
  
  print(f'''
Base: {base}
Altura: {altura}
Área: {area}
''')

calcular_area_retangulo()