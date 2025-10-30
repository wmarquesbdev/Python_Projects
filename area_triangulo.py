def calcular_area_triangulo():
  print('Calculo da área de um triângulo')
  
  base = float(input('Digite a base do triângulo: '))
  altura = float(input('Digite a altura do triângulo: '))
  
  area = (base * altura) / 2
  
  print(f'''
Base: {base}
Altura: {altura}
Área: {area}
''')
  
calcular_area_triangulo()