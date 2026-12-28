
class Conta:
    def __init__(self,numero,cliente):
        self.saldo = 0 #toda pessoa começa com o saldo da conta igual a zero
        self.numero = numero
        self.agencia = "0001"#Fformatação pre_definida
        self.cliente = cliente
        self.historico = Historico()

@classmethod #cria uma instancia da propria classe chamada
def nova_conta(cls,cliente,numero):#cls = Conta é como um self só que para a classe
    return numero,cliente 

@property #transforma o metodo em um atributo
def saldo(self):
    return self.saldo

@property
def numero(self):
    return self.numero

@property
def agencia(self):
    return self.agencia

@property
def cliente(self):
    return self.cliente

@property
def historico(self):
    return self.historico

def sacar(self,valor):
    saldo = self.saldo
    excedeu_saldo = valor>saldo
    
    if excedeu_saldo:
        print("Operação falhou")
    elif valor>0:
        self.saldo-=valor
        print("Saque realizado com sucesso")
        return True
    else:
        print("Operação falhou,valor informado invalido")
        return False

def depositar(self,valor):
    if valor>0:
        self.saldo+=valor
        print("Deposito realizado com sucesso")
    else:
        print("Operação falhou,valor informado invalido")
        return False
    return True