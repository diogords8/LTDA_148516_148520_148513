import meta


class Robo:

    def __init__(self, id, modelo, bateria, localizacao, estado):
        self.id = id
        self.modelo = modelo
        self.bateria = bateria
        self.localizacao = localizacao
        self.estado = estado

    def __str__(self):
        return self.id + " | " + self.modelo + " | bateria " + self.texto_bateria() + "% | " + self.localizacao + " | " + self.estado

    def get_id(self):
        return self.id

    def set_id(self, id):
        self.id = id

    def get_modelo(self):
        return self.modelo

    def set_modelo(self, modelo):
        self.modelo = modelo

    def get_bateria(self):
        return self.bateria

    def set_bateria(self, bateria):
        # A bateria nunca fica abaixo de 0 nem acima de 100.
        if bateria < meta.BATERIA_ZERO:
            bateria = meta.BATERIA_ZERO
        if bateria > meta.BATERIA_MAXIMA:
            bateria = meta.BATERIA_MAXIMA
        self.bateria = bateria

    def get_localizacao(self):
        return self.localizacao

    def set_localizacao(self, localizacao):
        self.localizacao = localizacao

    def get_estado(self):
        return self.estado

    def set_estado(self, estado):
        self.estado = estado

    def texto_bateria(self):
        valor = self.bateria
        if valor == int(valor):
            return str(int(valor))
        else:
            return str(valor)

    def carregar_bateria(self):
        # O carregamento enche a bateria até 100
        self.set_bateria(meta.BATERIA_MAXIMA)

    def alterar_localizacao(self, nova_localizacao):
        # O robô passa a estar no destino indicado
        self.set_localizacao(nova_localizacao)

    def esta_disponivel(self):
        if self.get_estado() == meta.ESTADO_ROBO_DISPONIVEL:
            return True
        else:
            return False
