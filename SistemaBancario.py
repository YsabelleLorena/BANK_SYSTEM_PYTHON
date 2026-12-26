

limite = 500
LIMITE_SAQUES=3
AGENCIA = "0001"
numero_da_conta = ""
usuarios = []
contas = []

def cadastrar(nome,data_de_nascimento,CPF,endereco):
   
    for u in usuarios:
        if u[2] == CPF:#verifica o indice 2 CPF
            print("Não pode existir CPF repetido")
            return
    usuario = [nome,data_de_nascimento,CPF,endereco]    
    usuarios.append(usuario)
    print("Usuario cadastrado com sucesso")
    
def criar_ContaCorrente(AGENCIA,numero_da_conta,usuario):
    
    #cada conta possui seu saldo,historico e número de saques
    saldo = 0
    historico = ""
    numero_saques=0 
    
    conta = [AGENCIA,numero_da_conta,usuario,saldo,historico,numero_saques]
    contas.append(conta)
    print("Conta cadastrada com sucesso")

def deposito(conta,valor):
    
    if valor <= 0:
        print("Não é posivel depositar valores negativos")
    else:
        conta[3] += valor #modifica o saldo
        conta[4] += f"Deposito:R${valor:.2f}\n"
        print("Deposito concluido")
    return conta[3]

def saque(conta,valor):
    if conta[3] == 0:
        print("Não possui saldo na conta")
    elif conta[5]>=LIMITE_SAQUES:
        print("Quantidade de saques atingida 3")
    elif valor>limite:
        print("Valor limite:500")
    elif valor>conta[3]:
        print("valor saque insuficiente")
    elif valor<=0:
        print("Valor saque invalido")
    else:
        conta[3]-=valor
        conta[4]+= f"Saque:R${valor:.2f}\n"
        conta[5]+=1 #quantidade de saques
    print("Saque concluido")
    return conta[3]
        
def extrato(conta):
    print("=========EXTRATO=========")
    print(conta[4])
    print(f"Saldo:R${conta[3]:.2f}")
    print("========================")
    return 

while True:
    
    print("==========MENU==========")
    print("1-CADASTRO")
    print("2-CONTA_CORRENTE")
    print("3-DEPOSITO")
    print("4-SAQUE")
    print("5-EXTRATO")
    op = int(input("->"))

    match(op):
    
        case 1:
            nome = input("Insira o nome de usuario:")
            data_de_nascimento = input("Insira a data de nascimento:")
            CPF = int(input("Insira o cpf:"))
            endereco = input("Insira o endereço:") 
            
            cadastrar(nome,data_de_nascimento,CPF,endereco)
        case 2:
            CPF = int(input("Informe o CPF do titular:"))
            usuario = None #nenhum usuario foi encontrado ainda
            
            for u in usuarios:
                if u[2] == CPF:
                    usuario = u #encontrado
                    break
            if usuario:
                numero_da_conta = len(contas)+1#cria o proximo numero da conta
                criar_ContaCorrente(AGENCIA,numero_da_conta,usuario)
            else:
                print("Usuario não encontrado")
        case 3:
            
            numero = int(input("informe o número da conta:"))
            conta_atual = None
            
            for c in contas:
                if c[1]==numero:
                    conta_atual=c
                    break
            if conta_atual:
                valor = float(input("Quanto deseja depositar:"))
                deposito(conta_atual,valor)
            else:
                print("Conta não encontrada")
            
        case 4:
            numero = int(input("informe o número da conta:"))
            conta_atual = None
                        
            for c in contas:
                if c[1]==numero:
                    conta_atual=c
                    break
                
            if conta_atual:
                valor = float(input("Quanto deseja sacar:"))
                saque(conta_atual,valor)
            else:
                print("Conta não encontrada")
                
        case 5:
            numero = int(input("informe o número da conta:"))
            conta_atual = None
                                    
            for c in contas:
                if c[1]==numero:
                    conta_atual=c
                    break
            if conta_atual:
                extrato(conta_atual)
            else:
                print("Conta não encontrada")

