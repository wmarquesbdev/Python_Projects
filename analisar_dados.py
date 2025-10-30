def analisar_dados_educacao_fisica():
    print('Departamento de Educação Física - Análise de Alunos')
    
    total_alunos = 50
    
    f_altura_maior_170 = 0
    total_masculino = 0
    m_status_bom = 0
    
    for i in range(total_alunos):
        print(f'\nInserindo dados do Aluno {i + 1}/{total_alunos}')
        
        matricula = input('Matrícula: ')
        sexo = input('Sexo (M/F): ').upper()
        altura = float(input('Altura (em cm): '))
        status = int(input('Status Físico (1-bom, 2-regular, 3-ruim): '))
        
        if sexo == 'F':
            if altura > 170:
                f_altura_maior_170 += 1
        elif sexo == 'M':
            total_masculino += 1
            if status == 1:
                m_status_bom += 1
    
    if total_masculino > 0:
        percent_m_bom = (m_status_bom / total_masculino) * 100
    else:
        percent_m_bom = 0.0

    print(f'''
Relatório Final (Baseado em {total_alunos} alunos)

a) Qtd. de alunas com altura > 170 cm: {f_altura_maior_170}

b) Total de alunos do sexo masculino: {total_masculino}
   - Desses, com status "bom": {m_status_bom}
   - % de alunos masc. com status "bom": {percent_m_bom:.2f}%
''')

analisar_dados_educacao_fisica()