import meta


class Localizacao:

    def __init__(self, codigo, nome, distancia_base):
        self.codigo = codigo
        # Código curto
        self.nome = nome
        # Nome para mostrar ao utilizador.
        self.distancia_base = distancia_base
        # Distância deste sítio até à base. Na base é 0.

    def __str__(self):
        return self.codigo + " - " + self.nome + " (distância à base: " + str(self.distancia_base) + ")"

    def get_codigo(self):
        # Getter: devolve o código sem deixar o resto do programa mexer direto no atributo.
        return self.codigo

    def set_codigo(self, codigo):
        # Setter: altera o código.
        self.codigo = codigo

    def get_nome(self):
        return self.nome

    def set_nome(self, nome):
        self.nome = nome

    def get_distancia_base(self):
        return self.distancia_base

    def set_distancia_base(self, distancia_base):
        self.distancia_base = distancia_base

    def texto_distancia(self):
        valor = self.distancia_base
        if valor == int(valor):
            return str(int(valor))
        else:
            return str(valor)
