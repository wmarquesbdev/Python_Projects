def calcular_conta_restaurante():
    print('Cardápio do Restaurante')
    print('1: Bife Acebolado (R$ 25,00)')
    print('2: Lasanha (R$ 30,00)')
    print('3: Prato Feito (R$ 18,00)')
    print('4: Porção de Fritas (R$ 22,00)')
    print('5: Suco (R$ 8,00)')
    
    opcao = int(input('Escolha o prato desejado: '))
    
    if opcao == 1:
        preco_prato = 25.00
    elif opcao == 2:
        preco_prato = 30.00
    elif opcao == 3:
        preco_prato = 18.00
    elif opcao == 4:
        preco_prato = 22.00
    elif opcao == 5:
        preco_prato = 8.00
    else:
        print('Opção inválida.')
        return
        
    gorjeta = input(f'Prato R$ {preco_prato:.2f}. Aceita pagar a gorjeta de 10%? (S/N): ').upper()
    
    if gorjeta == 'S':
        valor_final = preco_prato * 1.10
    else:
        valor_final = preco_prato
        
    print(f'\nValor Final a Pagar: R$ {valor_final:.2f}')

calcular_conta_restaurante()