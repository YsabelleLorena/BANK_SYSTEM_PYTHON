
saldo = 0
limite = 500
historico = ""
numero_saques=0
LIMITE_SAQUES=3

def deposito(valor):
    global saldo
    global historico
    
    if valor <= 0:
        print("Não é posivel depositar valores negativos")
    else:
        print("Deposito concluido")
        saldo += valor
        print("========================")
        historico += f"Deposito:R${valor:.2f}\n"
    return saldo

def saque(valor):
    global saldo
    global numero_saques
    global historico
    if saldo == 0:
        print("Não possui saldo na conta")
    elif numero_saques>=LIMITE_SAQUES:
        print("Quantidade de saques atingida 3")
    elif valor>500:
        print("Valor limite:500")
    elif valor>saldo:
        print("valor saque insuficiente")
    elif valor<=0:
        print("Valor saque invalido")
    else:
        saldo-=valor
        numero_saques +=1
        historico += f"Saque:R${valor:.2f}\n"
    print("========================")
    return saldo
        
def extrato():
    print("=========EXTRATO=========")
    print(historico)
    print(f"Saldo:R${saldo:.2f}")
    print("========================")
    return 



while True:
    
    print("==========MENU==========")
    print("1-DEPOSITO")
    print("2-SAQUE")
    print("3-EXTRATO")
    op = int(input("->"))

    match(op):
    
        case 1:
            valor = float(input("Quanto deseja depositar:"))
            deposito(valor)
        case 2:
            valor = float(input("Quanto deseja sacar:"))
            saque(valor)
        case 3:
            extrato()
