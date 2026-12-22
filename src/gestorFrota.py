import meta
from gestorDados import GestorDados
from tarefa import Tarefa


class GestorFrota:
    # Guarda as três listas de objetos e aplica as regras da frota.
    def __init__(self):
        self.lista_robos = []
        self.lista_tarefas = []
        self.lista_localizacoes = []
        self.gestor_dados = GestorDados()

    def carregar_datasets(self):
        print("A carregar os ficheiros...")
        self.lista_localizacoes = self.gestor_dados.carregar_localizacoes()
        codigos = []
        i = 0
        while i < len(self.lista_localizacoes):
            codigos.append(self.lista_localizacoes[i].get_codigo())
            i = i + 1
        self.lista_robos = self.gestor_dados.carregar_robos(codigos)
        ids_robos = []
        i = 0
        while i < len(self.lista_robos):
            ids_robos.append(self.lista_robos[i].get_id())
            i = i + 1
        self.lista_tarefas = self.gestor_dados.carregar_tarefas(codigos, ids_robos)
        print("Localizações carregadas: " + str(len(self.lista_localizacoes)))
        print("Robôs carregados: " + str(len(self.lista_robos)))
        print("Tarefas carregadas: " + str(len(self.lista_tarefas)))

    def procurar_robo(self, identificador):
        identificador = identificador.strip().upper()
        i = 0
        while i < len(self.lista_robos):
            if self.lista_robos[i].get_id() == identificador:
                return self.lista_robos[i]
            i = i + 1
        return None

    def procurar_tarefa(self, identificador):
        identificador = identificador.strip().upper()
        i = 0
        while i < len(self.lista_tarefas):
            if self.lista_tarefas[i].get_id() == identificador:
                return self.lista_tarefas[i]
            i = i + 1
        return None

    def procurar_localizacao(self, codigo):
        codigo = codigo.strip().upper()
        i = 0
        while i < len(self.lista_localizacoes):
            if self.lista_localizacoes[i].get_codigo() == codigo:
                return self.lista_localizacoes[i]
            i = i + 1
        return None

    def indice_da_tarefa(self, tarefa):
        i = 0
        while i < len(self.lista_tarefas):
            if self.lista_tarefas[i] == tarefa:
                return i
            i = i + 1
        return -1

    def ordenar_robos_por_id(self):
        i = 0
        while i < len(self.lista_robos):
            indice_menor = i
            j = i + 1
            while j < len(self.lista_robos):
                if self.lista_robos[j].get_id() < self.lista_robos[indice_menor].get_id():
                    indice_menor = j
                j = j + 1
            temporario = self.lista_robos[i]
            self.lista_robos[i] = self.lista_robos[indice_menor]
            self.lista_robos[indice_menor] = temporario
            i = i + 1

    def ordenar_localizacoes_por_nome(self):
        # Igual à ordenação dos robôs, mas compara o nomee .
        i = 0
        while i < len(self.lista_localizacoes):
            indice_menor = i
            j = i + 1
            while j < len(self.lista_localizacoes):
                nome_j = self.lista_localizacoes[j].get_nome().lower()
                nome_menor = self.lista_localizacoes[indice_menor].get_nome().lower()
                if nome_j < nome_menor:
                    indice_menor = j
                elif nome_j == nome_menor:
                    if self.lista_localizacoes[j].get_codigo() < self.lista_localizacoes[indice_menor].get_codigo():
                        indice_menor = j
                j = j + 1
            temporario = self.lista_localizacoes[i]
            self.lista_localizacoes[i] = self.lista_localizacoes[indice_menor]
            self.lista_localizacoes[indice_menor] = temporario
            i = i + 1

    def ordenar_tarefas_por_id(self):
        i = 0
        while i < len(self.lista_tarefas):
            indice_menor = i
            j = i + 1
            while j < len(self.lista_tarefas):
                if self.lista_tarefas[j].get_id() < self.lista_tarefas[indice_menor].get_id():
                    indice_menor = j
                j = j + 1
            temporario = self.lista_tarefas[i]
            self.lista_tarefas[i] = self.lista_tarefas[indice_menor]
            self.lista_tarefas[indice_menor] = temporario
            i = i + 1

    def pedir_texto(self, mensagem):
        texto = input(mensagem)
        texto = texto.strip()
        return texto

    def listar_robos(self):
        if len(self.lista_robos) == 0:
            print("Não há robôs carregados.")
            return
        self.ordenar_robos_por_id()
        print("")
        print("ID\tMODELO\tBATERIA\tLOCAL\tESTADO")
        i = 0
        while i < len(self.lista_robos):
            robo = self.lista_robos[i]
            print(robo.get_id() + "\t" + robo.get_modelo() + "\t" + robo.texto_bateria() + "%\t" + robo.get_localizacao() + "\t" + robo.get_estado())
            i = i + 1
        print("")

    def consultar_robo(self):
        identificador = self.pedir_texto("Id do robô: ")
        if identificador == "":
            print("O id não pode ficar vazio.")
            return
        robo = self.procurar_robo(identificador)
        if robo == None:
            print("Não existe nenhum robô com o id " + identificador.upper() + ".")
        else:
            print(robo)

    def listar_localizacoes(self):
        if len(self.lista_localizacoes) == 0:
            print("Não há localizações carregadas.")
            return
        self.ordenar_localizacoes_por_nome()
        print("")
        print("CÓDIGO\tNOME\tDISTÂNCIA À BASE")
        i = 0
        while i < len(self.lista_localizacoes):
            local = self.lista_localizacoes[i]
            print(local.get_codigo() + "\t" + local.get_nome() + "\t" + local.texto_distancia())
            i = i + 1
        print("")

    def pedir_codigo_localizacao(self, mensagem):
        codigo = self.pedir_texto(mensagem)
        if codigo == "":
            print("O código não pode ficar vazio.")
            return ""
        local = self.procurar_localizacao(codigo)
        if local == None:
            print("A localização " + codigo.upper() + " não existe.")
            return ""
        return local.get_codigo()

    def criar_tarefa(self):
        identificador = self.pedir_texto("Id da nova tarefa: ")
        if identificador == "":
            print("O id não pode ficar vazio.")
            return
        identificador = identificador.upper()
        if self.procurar_tarefa(identificador) != None:
            print("Já existe uma tarefa com o id " + identificador + ".")
            return
        descricao = self.pedir_texto("Descrição: ")
        if descricao == "":
            print("A descrição não pode ficar vazia.")
            return
        origem = self.pedir_codigo_localizacao("Código da origem: ")
        if origem == "":
            return
        destino = self.pedir_codigo_localizacao("Código do destino: ")
        if destino == "":
            return
        texto_prioridade = self.pedir_texto("Prioridade (baixa, média ou alta): ")
        prioridade = meta.canonico_prioridade(texto_prioridade)
        if prioridade == "":
            print("Prioridade inválida. Usa baixa, média ou alta.")
            return
        # Uma tarefa nova começa sempre pendente e sem robô.
        tarefa = Tarefa(identificador, descricao, origem, destino, prioridade, meta.ESTADO_TAREFA_PENDENTE, "")
        self.lista_tarefas.append(tarefa)
        print("Tarefa " + identificador + " criada.")

    def imprimir_tarefas_deste_estado(self, estado):
        encontrou = False
        i = 0
        while i < len(self.lista_tarefas):
            tarefa = self.lista_tarefas[i]
            if tarefa.get_estado() == estado:
                print("  " + str(tarefa))
                encontrou = True
            i = i + 1
        if encontrou == False:
            print("  (nenhuma)")

    def listar_tarefas(self):
        if len(self.lista_tarefas) == 0:
            print("Não há tarefas.")
            return
        self.ordenar_tarefas_por_id()
        print("")
        print("Pendentes:")
        self.imprimir_tarefas_deste_estado(meta.ESTADO_TAREFA_PENDENTE)
        print("Atribuídas:")
        self.imprimir_tarefas_deste_estado(meta.ESTADO_TAREFA_ATRIBUIDA)
        print("Em execução:")
        self.imprimir_tarefas_deste_estado(meta.ESTADO_TAREFA_EXECUCAO)
        print("Concluídas:")
        self.imprimir_tarefas_deste_estado(meta.ESTADO_TAREFA_CONCLUIDA)
        print("Canceladas:")
        self.imprimir_tarefas_deste_estado(meta.ESTADO_TAREFA_CANCELADA)
        print("")

    def tarefa_pode_ser_editada(self, tarefa):
        estado = tarefa.get_estado()
        if estado == meta.ESTADO_TAREFA_PENDENTE or estado == meta.ESTADO_TAREFA_ATRIBUIDA:
            return True
        else:
            return False

    def editar_tarefa(self):
        identificador = self.pedir_texto("Id da tarefa a editar: ")
        if identificador == "":
            print("O id não pode ficar vazio.")
            return
        tarefa = self.procurar_tarefa(identificador)
        if tarefa == None:
            print("Não existe nenhuma tarefa com o id " + identificador.upper() + ".")
            return
        if self.tarefa_pode_ser_editada(tarefa) == False:
            print("Não podes editar uma tarefa no estado \"" + tarefa.get_estado() + "\".")
            print("Só podes editar tarefas pendentes ou atribuídas.")
            return
        print("Tarefa atual: " + str(tarefa))
        print("Carrega Enter para manter o valor atual.")
        descricao = self.pedir_texto("Nova descrição: ")
        if descricao == "":
            descricao = tarefa.get_descricao()
        origem = self.pedir_texto("Novo código de origem: ")
        if origem == "":
            origem = tarefa.get_origem()
        else:
            local = self.procurar_localizacao(origem)
            if local == None:
                print("A origem " + origem.upper() + " não existe. A tarefa não foi alterada.")
                return
            origem = local.get_codigo()
        destino = self.pedir_texto("Novo código de destino: ")
        if destino == "":
            destino = tarefa.get_destino()
        else:
            local = self.procurar_localizacao(destino)
            if local == None:
                print("O destino " + destino.upper() + " não existe. A tarefa não foi alterada.")
                return
            destino = local.get_codigo()
        texto_prioridade = self.pedir_texto("Nova prioridade (baixa, média ou alta): ")
        if texto_prioridade == "":
            prioridade = tarefa.get_prioridade()
        else:
            prioridade = meta.canonico_prioridade(texto_prioridade)
            if prioridade == "":
                print("Prioridade inválida. A tarefa não foi alterada.")
                return
        tarefa.set_descricao(descricao)
        tarefa.set_origem(origem)
        tarefa.set_destino(destino)
        tarefa.set_prioridade(prioridade)
        print("Tarefa atualizada: " + str(tarefa))

    def apagar_tarefa(self):
        identificador = self.pedir_texto("Id da tarefa a apagar: ")
        if identificador == "":
            print("O id não pode ficar vazio.")
            return
        tarefa = self.procurar_tarefa(identificador)
        if tarefa == None:
            print("Não existe nenhuma tarefa com o id " + identificador.upper() + ".")
            return
        estado = tarefa.get_estado()
        if estado != meta.ESTADO_TAREFA_PENDENTE and estado != meta.ESTADO_TAREFA_CANCELADA:
            print("Só podes apagar tarefas pendentes ou canceladas.")
            print("Esta tarefa está \"" + estado + "\".")
            return
        print("Vais apagar: " + str(tarefa))
        resposta = self.pedir_texto("Confirmar? (s/n): ")
        resposta = resposta.lower()
        if resposta != "s" and resposta != "sim":
            print("Operação cancelada.")
            return
        indice = self.indice_da_tarefa(tarefa)
        if indice >= 0:
            self.lista_tarefas.pop(indice)
            print("Tarefa apagada.")

    def atribuir_tarefa(self):
        id_tarefa = self.pedir_texto("Id da tarefa pendente: ")
        if id_tarefa == "":
            print("O id da tarefa não pode ficar vazio.")
            return
        tarefa = self.procurar_tarefa(id_tarefa)
        if tarefa == None:
            print("Não existe nenhuma tarefa com o id " + id_tarefa.upper() + ".")
            return
        if tarefa.get_estado() != meta.ESTADO_TAREFA_PENDENTE:
            print("Só podes atribuir tarefas pendentes. Esta está \"" + tarefa.get_estado() + "\".")
            return
        id_robo = self.pedir_texto("Id do robô: ")
        if id_robo == "":
            print("O id do robô não pode ficar vazio.")
            return
        robo = self.procurar_robo(id_robo)
        if robo == None:
            print("Não existe nenhum robô com o id " + id_robo.upper() + ".")
            return
        if robo.esta_disponivel() == False:
            print("O robô " + robo.get_id() + " não está disponível (estado: " + robo.get_estado() + ").")
            return
        if robo.get_bateria() < meta.BATERIA_MINIMA:
            print("O robô " + robo.get_id() + " tem bateria " + robo.texto_bateria() + "%, abaixo do mínimo de " + str(meta.BATERIA_MINIMA) + "%.")
            return
        tarefa.set_estado(meta.ESTADO_TAREFA_ATRIBUIDA)
        tarefa.set_robo_atribuido(robo.get_id())
        robo.set_estado(meta.ESTADO_ROBO_OCUPADO)
        print("Tarefa " + tarefa.get_id() + " atribuída ao robô " + robo.get_id() + ".")
        print("O robô passou a ocupado.")

    def executar_tarefa(self):
        id_tarefa = self.pedir_texto("Id da tarefa a executar: ")
        if id_tarefa == "":
            print("O id não pode ficar vazio.")
            return
        tarefa = self.procurar_tarefa(id_tarefa)
        if tarefa == None:
            print("Não existe nenhuma tarefa com o id " + id_tarefa.upper() + ".")
            return
        estado = tarefa.get_estado()
        if estado != meta.ESTADO_TAREFA_ATRIBUIDA and estado != meta.ESTADO_TAREFA_EXECUCAO:
            print("Só podes executar uma tarefa atribuída ou em execução.")
            print("Esta tarefa está \"" + estado + "\".")
            return
        robo = self.procurar_robo(tarefa.get_robo_atribuido())
        if robo == None:
            print("O robô atribuído já não existe. A tarefa não foi executada.")
            return
        destino = self.procurar_localizacao(tarefa.get_destino())
        if destino == None:
            print("O destino da tarefa já não existe. A tarefa não foi executada.")
            return
        tarefa.set_estado(meta.ESTADO_TAREFA_EXECUCAO)
        print("A tarefa " + tarefa.get_id() + " está em execução.")
        # Consumo = distância à base do destino × 0.2.
        consumo = destino.get_distancia_base() * meta.FATOR_CONSUMO
        consumo = meta.arredondar_uma_casa(consumo)
        nova_bateria = robo.get_bateria() - consumo
        nova_bateria = meta.arredondar_uma_casa(nova_bateria)
        if nova_bateria < meta.BATERIA_ZERO:
            print("A bateria não chega para o percurso. Fica a 0% e a tarefa conclui na mesma.")
            nova_bateria = meta.BATERIA_ZERO
        robo.set_bateria(nova_bateria)
        robo.alterar_localizacao(destino.get_codigo())
        tarefa.set_estado(meta.ESTADO_TAREFA_CONCLUIDA)
        robo.set_estado(meta.ESTADO_ROBO_DISPONIVEL)
        print("Consumo: " + str(consumo) + "%.")
        print("Tarefa concluída. O robô " + robo.get_id() + " está em " + robo.get_localizacao() + " com " + robo.texto_bateria() + "% e voltou a disponível.")

    def carregar_robo(self):
        identificador = self.pedir_texto("Id do robô a carregar: ")
        if identificador == "":
            print("O id não pode ficar vazio.")
            return
        robo = self.procurar_robo(identificador)
        if robo == None:
            print("Não existe nenhum robô com o id " + identificador.upper() + ".")
            return
        # Um robô ocupado ainda tem uma tarefa carrega-lo deixava a tarefa incoerente
        if robo.get_estado() == meta.ESTADO_ROBO_OCUPADO:
            print("O robô " + robo.get_id() + " está ocupado. Termina ou mantém a tarefa antes de carregar.")
            return
        print("O robô " + robo.get_id() + " passou a carregamento.")
        robo.set_estado(meta.ESTADO_ROBO_CARREGAMENTO)
        robo.carregar_bateria()
        robo.set_estado(meta.ESTADO_ROBO_DISPONIVEL)
        print("Carregamento concluído. Bateria a " + robo.texto_bateria() + "% e estado disponível.")

    def consultar_estado_frota(self):
        total = len(self.lista_robos)
        disponiveis = 0
        ocupados = 0
        em_carregamento = 0
        indisponiveis = 0
        soma_bateria = 0
        i = 0
        while i < total:
            robo = self.lista_robos[i]
            soma_bateria = soma_bateria + robo.get_bateria()
            estado = robo.get_estado()
            if estado == meta.ESTADO_ROBO_DISPONIVEL:
                disponiveis = disponiveis + 1
            elif estado == meta.ESTADO_ROBO_OCUPADO:
                ocupados = ocupados + 1
            elif estado == meta.ESTADO_ROBO_CARREGAMENTO:
                em_carregamento = em_carregamento + 1
            elif estado == meta.ESTADO_ROBO_INDISPONIVEL:
                indisponiveis = indisponiveis + 1
            else:
                print("Aviso: estado de robô desconhecido em " + robo.get_id() + ".")
            i = i + 1
        tabela = []
        tabela.append(["Disponíveis", str(disponiveis)])
        tabela.append(["Ocupados", str(ocupados)])
        tabela.append(["Em carregamento", str(em_carregamento)])
        tabela.append(["Indisponíveis", str(indisponiveis)])
        print("")
        print("Total de robôs: " + str(total))
        linha = 0
        while linha < len(tabela):
            print(tabela[linha][0] + ": " + tabela[linha][1])
            linha = linha + 1
        try:
            media = soma_bateria / total
        except ZeroDivisionError:
            print("Bateria média: não há robôs para calcular.")
        else:
            media = meta.arredondar_uma_casa(media)
            print("Bateria média: " + str(media) + "%")
        print("")
