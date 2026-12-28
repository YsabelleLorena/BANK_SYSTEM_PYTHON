class Conta_Corrente(Conta):
    def __init__(self,saldo,numero,agencia,cliente,historico,limite,limite_saques):
        super().__init__(saldo,numero,agencia,cliente,historico)
        self.limite = limite
        self.limite_saques = limite_saques
