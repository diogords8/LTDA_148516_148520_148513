# Constantes do projetoo

SEPARADOR = ","

FICHEIRO_ROBOS = "robots.csv"
FICHEIRO_LOCALIZACOES = "locations.csv"
FICHEIRO_TAREFAS = "tasks.csv"


# Robô: 
INDICE_ROBO_ID = 0
INDICE_ROBO_MODELO = 1
INDICE_ROBO_BATERIA = 2
INDICE_ROBO_LOCALIZACAO = 3
INDICE_ROBO_ESTADO = 4
NUMERO_COLUNAS_ROBO = 5

# Localização: 
INDICE_LOC_CODIGO = 0
INDICE_LOC_NOME = 1
INDICE_LOC_DISTANCIA = 2
NUMERO_COLUNAS_LOCALIZACAO = 3

# Tarefa: 
INDICE_TAR_ID = 0
INDICE_TAR_DESCRICAO = 1
INDICE_TAR_ORIGEM = 2
INDICE_TAR_DESTINO = 3
INDICE_TAR_PRIORIDADE = 4
INDICE_TAR_ESTADO = 5
INDICE_TAR_ROBO = 6
NUMERO_COLUNAS_TAREFA = 7

BATERIA_MINIMA = 25
BATERIA_MAXIMA = 100
BATERIA_ZERO = 0
FATOR_CONSUMO = 0.2

ESTADO_ROBO_DISPONIVEL = "disponível"
ESTADO_ROBO_OCUPADO = "ocupado"
ESTADO_ROBO_CARREGAMENTO = "carregamento"
ESTADO_ROBO_INDISPONIVEL = "indisponível"

ESTADO_TAREFA_PENDENTE = "pendente"
ESTADO_TAREFA_ATRIBUIDA = "atribuída"
ESTADO_TAREFA_EXECUCAO = "em execução"
ESTADO_TAREFA_CONCLUIDA = "concluída"
ESTADO_TAREFA_CANCELADA = "cancelada"

PRIORIDADE_BAIXA = "baixa"
PRIORIDADE_MEDIA = "média"
PRIORIDADE_ALTA = "alta"


def normalizar_texto(texto):
    # Passa o texto a minúsculas e tira acentos
    # Assim por exemplo "Média", "media" e "média" contam como a mesma palavra
    texto = texto.strip().lower()
    resultado = ""
    i = 0
    while i < len(texto):
        letra = texto[i]
        if letra == "á" or letra == "à" or letra == "ã" or letra == "â":
            resultado = resultado + "a"
        elif letra == "é" or letra == "ê":
            resultado = resultado + "e"
        elif letra == "í":
            resultado = resultado + "i"
        elif letra == "ó" or letra == "ô" or letra == "õ":
            resultado = resultado + "o"
        elif letra == "ú":
            resultado = resultado + "u"
        elif letra == "ç":
            resultado = resultado + "c"
        else:
            resultado = resultado + letra
        i = i + 1
    return resultado


def canonico_estado_robo(texto):
    normal = normalizar_texto(texto)
    if normal == "disponivel":
        return ESTADO_ROBO_DISPONIVEL
    elif normal == "ocupado":
        return ESTADO_ROBO_OCUPADO
    elif normal == "carregamento":
        return ESTADO_ROBO_CARREGAMENTO
    elif normal == "indisponivel":
        return ESTADO_ROBO_INDISPONIVEL
    else:
        return ""


def canonico_estado_tarefa(texto):
    normal = normalizar_texto(texto)
    normal = normal.replace("_", " ")
    if normal == "pendente":
        return ESTADO_TAREFA_PENDENTE
    elif normal == "atribuida":
        return ESTADO_TAREFA_ATRIBUIDA
    elif normal == "em execucao":
        return ESTADO_TAREFA_EXECUCAO
    elif normal == "concluida":
        return ESTADO_TAREFA_CONCLUIDA
    elif normal == "cancelada":
        return ESTADO_TAREFA_CANCELADA
    else:
        return ""


def canonico_prioridade(texto):
    normal = normalizar_texto(texto)
    if normal == "baixa":
        return PRIORIDADE_BAIXA
    elif normal == "media":
        return PRIORIDADE_MEDIA
    elif normal == "alta":
        return PRIORIDADE_ALTA
    else:
        return ""


def arredondar_uma_casa(valor):
    return int(valor * 10 + 0.5) / 10