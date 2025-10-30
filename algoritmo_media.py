def calcular_media():
  nome = input('Digite seu nome: ')
  disciplina = input('Digite o nome da disciplina: ')
  nota1 = float(input('Digite a nota 1: '))
  nota2 = float(input('Digite a nota 2: '))
  nota3 = float(input('Digite a nota 3: '))
  nota4 = float(input('Digite a nota 4: '))
  
  media = (nota1 + nota2 + nota3 + nota4) / 4

  print(f'''
Nome: {nome}
Disciplina: {disciplina}
Nota 1: {nota1}
Nota 2: {nota2}
Nota 3: {nota3}
Nota 4: {nota4}
Média: {media}
''')
  
calcular_media()