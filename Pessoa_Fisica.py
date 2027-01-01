class Pessoa_Fisica(Cliente):
    def __init__(self,nome,data_nascimento,cpf,endereco):
        super(). __init__(endereco)
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento=data_nascimento
            