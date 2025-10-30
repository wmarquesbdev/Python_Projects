def saudar_por_turno():
    print('Saudação por Turno')
    
    turno = input('Em que turno você estuda? (M-Matutino, V-Vespertino, N-Noturno): ').upper()
    
    if turno == 'M':
        mensagem = "Bom Dia!"
    elif turno == 'V':
        mensagem = "Boa Tarde!"
    elif turno == 'N':
        mensagem = "Boa Noite!"
    else:
        mensagem = "Valor Inválido!"
        
    print(f'''
Turno digitado: {turno}

{mensagem}
''')

saudar_por_turno()