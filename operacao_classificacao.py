def operar_e_classificar_numero():
    print('Calculadora e Classificadora')
    
    num1 = float(input('Digite o primeiro número: '))
    num2 = float(input('Digite o segundo número: '))
    operacao = input('Qual operação deseja? (+, -, *, /): ')
    
    if operacao == '+':
        resultado = num1 + num2
    elif operacao == '-':
        resultado = num1 - num2
    elif operacao == '*':
        resultado = num1 * num2
    elif operacao == '/':
        if num2 != 0:
            resultado = num1 / num2
        else:
            resultado = 0 
    else:
        resultado = 0

    if operacao not in ['+', '-', '*', '/'] or (operacao == '/' and num2 == 0):
        class_par_impar = "N/A"
        class_pos_neg = "N/A"
        class_int_dec = "Operação Inválida ou Divisão por Zero"
    else:
        class_par_impar = "Par" if resultado % 2 == 0 else "Ímpar"
        
        if resultado > 0:
            class_pos_neg = "Positivo"
        elif resultado < 0:
            class_pos_neg = "Negativo"
        else:
            class_pos_neg = "Zero"
            
        class_int_dec = "Inteiro" if resultado == int(resultado) else "Decimal"
        
    print(f'''
Cálculo: {num1} {operacao} {num2}
Resultado: {resultado}

- {class_par_impar}
- {class_pos_neg}
- {class_int_dec}
''')

operar_e_classificar_numero()