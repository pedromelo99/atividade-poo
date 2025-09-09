agencia = int
tipo_conta = str
numero = int
nome = str
sobrenome = str
cpf = str
email = str
saldo = float


class pessoa:
    def __init__ (self, nome, sobrenome, email, agencia, tipo_conta, numero, cpf, saldo):
        self.nome = nome
        self.sobrenome = sobrenome
        self.email = email
        self.agencia = agencia
        self.tipo_conta = tipo_conta
        self.numero = numero
        self.cpf = cpf
        self.saldo = saldo

    def exibir_dados (self):
        print ({self.nome})
        print({self.sobrenome})
        print({self.email})
        print({self.agencia})
        print({self.tipo_conta})
        print({self.numero})
        print({self.cpf})
        print({self.saldo})