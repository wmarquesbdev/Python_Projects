def ler_dados_pessoa():
    print('Cadastro de Pessoa')
    
    nome = input('Nome: ')
    sexo = input('Sexo (M/F): ').upper()
    estado_civil = input('Estado Civil: ').upper()
    
    if sexo == 'F' and estado_civil == 'CASADA':
        tempo_casada = input('Tempo de casada (anos): ')
        print(f'\n{nome}, {estado_civil} há {tempo_casada} anos.')
    else:
        print(f'\n{nome}, Sexo: {sexo}, Estado Civil: {estado_civil}')

ler_dados_pessoa()