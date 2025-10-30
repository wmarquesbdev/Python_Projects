def calcular_idade_detalhada():
    print('Calculadora de Idade')
    
    ano_nascimento = int(input('Digite o ano de nascimento: '))
    ano_atual = int(input('Digite o ano atual: '))
    
    idade_anos = ano_atual - ano_nascimento
    idade_meses = idade_anos * 12
    idade_dias = idade_anos * 365
    idade_semanas = idade_dias / 7
    
    print(f'''
--- Idade Detalhada ---
a) Idade em anos: {idade_anos}
b) Idade em meses: {idade_meses}
c) Idade em dias: {idade_dias}
d) Idade em semanas: {idade_semanas:.0f}
''')
    
calcular_idade_detalhada()