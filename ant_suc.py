def mostrar_antecessor_sucessor():
    print('Antecessor e Sucessor')
    
    numero = int(input('Digite um número inteiro: '))
    
    antecessor = numero - 1
    sucessor = numero + 1
    
    print(f'''
--- Resultado ---
Número: {numero}
Antecessor: {antecessor}
Sucessor: {sucessor}
''')

mostrar_antecessor_sucessor()