def calculo_saldo():
  print('Sistema de verificação de Saldo')
  
  account_number = input('Digite o número da conta: ')
  user_balance = float(input('Digite o saldo: '))
  user_debit = float(input('Digite o valor de saque: '))
  user_credit = float(input('Digite o valor de depósito: '))
  
  current_balance = user_balance - user_debit + user_credit
  
  balance_situation = 'Positivo' if current_balance >= 0 else 'Negativo'
  
  print(f'''
Conta: {account_number}
Saldo anterior: {user_balance}
Valor de saque: {user_debit}
Valor de depósito: {user_credit}
Saldo atual: {current_balance}
Situação: Saldo {balance_situation}
''')
  
calculo_saldo()