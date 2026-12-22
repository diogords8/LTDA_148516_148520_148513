class Tarefa: 

    def __init__(self, id, descricao, origem, destino, prioridade, estado, robo_atribuido):
        self.id = id
        self.descricao = descricao
        self.origem = origem
        self.destino = destino
        self.prioridade = prioridade
        self.estado = estado
        self.robo_atribuido = robo_atribuido



    def __str__(self):
        if self.robo_atribuido == "":
            texto_robo = "sem robô"
        else:
            texto_robo = self.robo_atribuido
        return self.id + " | " + self.descricao + " | " + self.origem + " -> " + self.destino + " | " + self.prioridade + " | " + self.estado + " | " + texto_robo

    def get_id(self):
        return self.id

    def set_id(self, id):
        self.id = id

    def get_descricao(self):
        return self.descricao

    def set_descricao(self, descricao):
        self.descricao = descricao

    def get_origem(self):
        return self.origem

    def set_origem(self, origem):
        self.origem = origem


    def get_destino(self):
        return self.destino

    def set_destino(self, destino):
        self.destino = destino

    def get_prioridade(self):
        return self.prioridade


    def set_prioridade(self, prioridade):
        self.prioridade = prioridade

    def get_estado(self):
        return self.estado

    def set_estado(self, estado):
        self.estado = estado

    def get_robo_atribuido(self):
        return self.robo_atribuido

    def set_robo_atribuido(self, robo_atribuido):
        self.robo_atribuido = robo_atribuido
