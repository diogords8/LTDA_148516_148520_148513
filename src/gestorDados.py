import meta
from localizacao import Localizacao
from robo import Robo
from tarefa import Tarefa


class GestorDados:

    def __init__(self):
        # Não guarda dados. As listas ficam no GestorFrota.
        pass

    def abrir_ficheiro(self, nome):
        try:
            ficheiro = open("data/" + nome, "r", encoding="utf-8")
            return ficheiro
        except FileNotFoundError:
            ficheiro = open("../data/" + nome, "r", encoding="utf-8")
            return ficheiro

    def limpar_campo(self, campo):
        campo = campo.strip()
        if len(campo) >= 2:
            if campo[0] == '"' and campo[len(campo) - 1] == '"':
                campo = campo[1:len(campo) - 1]
                campo = campo.strip()
        return campo

    def partir_linha(self, linha):
        partes = linha.split(meta.SEPARADOR)
        i = 0
        while i < len(partes):
            partes[i] = self.limpar_campo(partes[i])
            i = i + 1
        return partes

    def texto_para_float(self, texto):
        resultado = ""
        i = 0
        while i < len(texto):
            if texto[i] == ",":
                resultado = resultado + "."
            else:
                resultado = resultado + texto[i]
            i = i + 1
        return float(resultado)

    def carregar_localizacoes(self):
        lista = []
        codigos_vistos = []
        ficheiro = None
        try:
            # Abre locations.csv para leitura.
            ficheiro = self.abrir_ficheiro(meta.FICHEIRO_LOCALIZACOES)
            numero_linha = 0
            # Percorre o ficheiro uma linha de cada vez.
            for linha in ficheiro:
                linha = linha.strip()
                # Linha vazia: ignora e passa à seguinte.
                if linha == "":
                    continue
                numero_linha = numero_linha + 1
                if numero_linha == 1:
                    continue
                partes = self.partir_linha(linha)
                if len(partes) != meta.NUMERO_COLUNAS_LOCALIZACAO:
                    print("Aviso: localização ignorada (número de colunas errado): " + linha)
                    continue
                codigo = partes[meta.INDICE_LOC_CODIGO].upper()
                nome = partes[meta.INDICE_LOC_NOME]
                if codigo == "" or nome == "":
                    print("Aviso: localização ignorada (código ou nome vazio): " + linha)
                    continue
                if codigo in codigos_vistos:
                    print("Aviso: localização ignorada (código repetido): " + codigo)
                    continue
                try:
                    distancia = self.texto_para_float(partes[meta.INDICE_LOC_DISTANCIA])
                except ValueError:
                    print("Aviso: localização ignorada (distância inválida): " + linha)
                    continue
                else:
                    # O else do try só corre se a conversão não deu erro.
                    if distancia < 0:
                        print("Aviso: localização ignorada (distância negativa): " + linha)
                        continue
                localizacao = Localizacao(codigo, nome, distancia)
                lista.append(localizacao)
                codigos_vistos.append(codigo)
        except FileNotFoundError:
            print("Erro: não encontrei o ficheiro de localizações.")
        finally:
            # Fecha o ficheiro mesmo que tenha havido um erro a meio.
            if ficheiro != None:
                ficheiro.close()
        return lista

    def carregar_robos(self, codigos_localizacao):
        lista = []
        ids_vistos = []
        ficheiro = None
        try:
            ficheiro = self.abrir_ficheiro(meta.FICHEIRO_ROBOS)
            numero_linha = 0
            for linha in ficheiro:
                linha = linha.strip()
                if linha == "":
                    continue
                numero_linha = numero_linha + 1
                if numero_linha == 1:
                    continue
                partes = self.partir_linha(linha)
                if len(partes) != meta.NUMERO_COLUNAS_ROBO:
                    print("Aviso: robô ignorado (número de colunas errado): " + linha)
                    continue
                identificador = partes[meta.INDICE_ROBO_ID].upper()
                modelo = partes[meta.INDICE_ROBO_MODELO]
                codigo_local = partes[meta.INDICE_ROBO_LOCALIZACAO].upper()
                if identificador == "" or modelo == "":
                    print("Aviso: robô ignorado (id ou modelo vazio): " + linha)
                    continue
                if identificador in ids_vistos:
                    print("Aviso: robô ignorado (id repetido): " + identificador)
                    continue
                try:
                    bateria = self.texto_para_float(partes[meta.INDICE_ROBO_BATERIA])
                except ValueError:
                    print("Aviso: robô ignorado (bateria inválida): " + linha)
                    continue
                if bateria < meta.BATERIA_ZERO or bateria > meta.BATERIA_MAXIMA:
                    print("Aviso: robô ignorado (bateria fora de 0 a 100): " + linha)
                    continue
                if codigo_local not in codigos_localizacao:
                    print("Aviso: robô ignorado (localização inexistente): " + linha)
                    continue
                estado = meta.canonico_estado_robo(partes[meta.INDICE_ROBO_ESTADO])
                if estado == "":
                    print("Aviso: robô ignorado (estado inválido): " + linha)
                    continue
                robo = Robo(identificador, modelo, bateria, codigo_local, estado)
                lista.append(robo)
                ids_vistos.append(identificador)
        except FileNotFoundError:
            print("Erro: não encontrei o ficheiro de robôs.")
        finally:
            if ficheiro != None:
                ficheiro.close()
        return lista

    def carregar_tarefas(self, codigos_localizacao, ids_robos):
        lista = []
        ids_vistos = []
        ficheiro = None
        try:
            ficheiro = self.abrir_ficheiro(meta.FICHEIRO_TAREFAS)
            numero_linha = 0
            for linha in ficheiro:
                linha = linha.strip()
                if linha == "":
                    continue
                numero_linha = numero_linha + 1
                if numero_linha == 1:
                    continue
                partes = self.partir_linha(linha)
                if len(partes) == meta.NUMERO_COLUNAS_TAREFA - 1:
                    partes.append("")
                if len(partes) != meta.NUMERO_COLUNAS_TAREFA:
                    print("Aviso: tarefa ignorada (número de colunas errado): " + linha)
                    continue
                identificador = partes[meta.INDICE_TAR_ID].upper()
                descricao = partes[meta.INDICE_TAR_DESCRICAO]
                origem = partes[meta.INDICE_TAR_ORIGEM].upper()
                destino = partes[meta.INDICE_TAR_DESTINO].upper()
                robo_id = partes[meta.INDICE_TAR_ROBO].upper()
                if identificador == "" or descricao == "":
                    print("Aviso: tarefa ignorada (id ou descrição vazios): " + linha)
                    continue
                if identificador in ids_vistos:
                    print("Aviso: tarefa ignorada (id repetido): " + identificador)
                    continue
                if origem not in codigos_localizacao or destino not in codigos_localizacao:
                    print("Aviso: tarefa ignorada (origem ou destino inexistente): " + linha)
                    continue
                prioridade = meta.canonico_prioridade(partes[meta.INDICE_TAR_PRIORIDADE])
                if prioridade == "":
                    print("Aviso: tarefa ignorada (prioridade inválida): " + linha)
                    continue
                estado = meta.canonico_estado_tarefa(partes[meta.INDICE_TAR_ESTADO])
                if estado == "":
                    print("Aviso: tarefa ignorada (estado inválido): " + linha)
                    continue
                if estado == meta.ESTADO_TAREFA_PENDENTE or estado == meta.ESTADO_TAREFA_CANCELADA:
                    if robo_id != "":
                        print("Aviso: tarefa ignorada (pendente/cancelada não deve ter robô): " + linha)
                        continue
                else:
                    if robo_id == "" or robo_id not in ids_robos:
                        print("Aviso: tarefa ignorada (robô atribuído em falta ou inexistente): " + linha)
                        continue
                tarefa = Tarefa(identificador, descricao, origem, destino, prioridade, estado, robo_id)
                lista.append(tarefa)
                ids_vistos.append(identificador)
        except FileNotFoundError:
            print("Erro: não encontrei o ficheiro de tarefas.")
        finally:
            if ficheiro != None:
                ficheiro.close()
        return lista
