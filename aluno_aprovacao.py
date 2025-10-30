def calculo_media_aprovacao():
  print('Sistema de cálculo da Situação Escolar do aluno (Aprovado ou Reprovado).')
  nome = input('Digite seu nome: ')
  nota1 = float(input('Digite a nota 1: '))
  nota2 = float(input('Digite a nota 2: '))
  nota3 = float(input('Digite a nota 3: '))
  
  media = (nota1 +  nota2 + nota3) / 3
  
  situacao_aluno = 'Aprovado' if media >= 6.0 else 'Reprovado'
  
  print(f'''
Nome: {nome}
Notas: {nota1}, {nota2} e {nota3}
Média: {media}
Situação: {situacao_aluno}
''')

calculo_media_aprovacao()