class Pessoa_Fisica(Cliente):
    def __init__(self,endereco,contas,cpf,nome,data):
        super(). __init__(endereco,contas)
        self.cpf = cpf
        self.nome = nome
        self.data = data
            