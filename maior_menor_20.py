def encontrar_maior_menor():
    print('Maior e Menor de 20 Números')
    
    num = int(input('Digite o 1º número: '))
    maior = num
    menor = num
    
    for i in range(19):
        num = int(input(f'Digite o {i + 2}º número: '))
        if num > maior:
            maior = num
        if num < menor:
            menor = num
            
    print(f'''
--- Resultado ---
Maior número informado: {maior}
Menor número informado: {menor}
''')

encontrar_maior_menor()