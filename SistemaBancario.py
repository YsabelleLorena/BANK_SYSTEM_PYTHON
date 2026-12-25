
saldo = 0
limite = 500
historico = ""
numero_saques=0
LIMITE_SAQUES=3
 
print("uhuuuuuuuuuuuuuuuuu")

def deposito(valor):
    global saldo
    global historico
    
    if valor <= 0:
        print("Não é posivel depositar valores negativos")
    else:
      saldo += valor
      historico += f"Deposito:R${valor:.2f}\n"
    return saldo

def saque(valor):
    global saldo
    global numero_saques
    global historico
    if saldo==0:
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
    return saldo
        
def extrato():
    print(historico)
    print(f"Saldo:R${saldo:.2f}")
  
deposito(900)
saque(100)
saque(100)
saque(100)
saque(100)
extrato()