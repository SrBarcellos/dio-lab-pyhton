def menu_operacoes():
    menu = " Menu "
    opcao1 = "D - Deposito"
    opcao2 = "S - Saque"
    opcao3 = "E - Extrato"
    opcao4 = "X - Sair"
    print(menu.center(30, "="))
    print("|" + opcao1.center(28) + "|" )
    print("|" + opcao2.center(28) + "|" )
    print("|" + opcao3.center(28) + "|" )
    print("|" + opcao4.center(28) + "|" )
    print("=" * 30)
  

def funcao_deposito(valor):

    global saldo_conta
    global ver_extrato
    if valor > 0: 
        saldo_conta += valor
        print("Deposito conluido!")
        print(f"Saldo atual: R$ {saldo_conta:,.2f}")
        print("\n")

        ver_extrato += " " + str(valor)
    else:
        print("Valor informato menor ou igual a 0!")

    
def funcao_saque(retirada):
  
    global contador_saque 
    global saque_total
    global saldo_conta
    global ver_extrato
    
    if contador_saque < 3:
       if retirada > 0 and retirada <= saldo_conta:
            if retirada <= 500:
                contador_saque += 1
                
                saldo_conta -= retirada
                #saque_total += retirada

                print("Saque concluido!")
                print(f"Saldo atual: R$ {saldo_conta:,.2f}")
                print("\n")
                ver_extrato += " -" + str(retirada)
            else:
                print("Valor deve ser menor que R$ 500 reais! ")
       else:
           print("Valor menor que zero ou saldo insuficiente!")     
    else:
       print("Saque indisponivel, já foram efetuados 3!")

def funcao_extrato():
    
    global ver_extrato
    ver_extrato += " "
    palavra = ''
    for letra in ver_extrato:
        if letra != ' ':
            palavra += letra
        else:
            print(f"R$ {palavra}"+"0")
            palavra = ''
            
    print(f"Saldo atual R$ {saldo_conta}")

##############

saldo_conta = float(500)
ver_extrato = str(saldo_conta)
contador_saque = int(0)
#saque_total = float(0)

operacao = ''
while operacao != 'X':
    menu_operacoes()
    operacao = input("Entre com a operação desejada:").upper()
    print("\n")
    
    if operacao == 'D':
       
        quant = float(input("Informe o valor para deposito:"))
        funcao_deposito(quant)
        
    elif operacao == 'S':
               
       quant = float(input("Informe o valor: "))
       funcao_saque(quant)
       
    elif operacao == 'E':
    
        print("Segue visualização do extrato:")
        funcao_extrato()
        print("\n")
           
    elif operacao == 'X':
    
        print("Sistema finalizado")
       
    else:
        print("Escolha entre: D - Deposito, S - Saque, E - Extrato, X - Sair")
        print("\n")
      