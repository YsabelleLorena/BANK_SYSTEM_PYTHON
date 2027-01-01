class Conta_Corrente(Conta):
    def __init__(self,numero,cliente,limite=500,limite_saques=3):
        super().__init__(numero,cliente)
        self.limite = limite
        self.limite_saques = limite_saques
        
    def sacar(self,valor):
        numero_saques = len(
            [transacao for transacao in 
             self.historico.transacoes if 
             transacao["tipo"]==saque. __nome__]
        )
        if excedeu_limite:
            print("Operaçaõ falhou,valor maximo passou do limite")
        elif excedeu_saques:
            print("Operação falhou quantidade maxima de saques")
        else:
            return super().sacar(valor)
        return false
    
    def __str__(self):
        return f"""\
            Agencia:\t{self.agencia}
            C/C:\t{self.numero}
            Titular:\t{self.cliente.nome}
        """