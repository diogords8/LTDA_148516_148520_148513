from gestorFrota import GestorFrota


def mostrar_menu():
    print("")
    print("========== RoboFleet ==========")
    print("1  - Carregar dados dos CSV")
    print("2  - Listar robôs")
    print("3  - Consultar robô")
    print("4  - Listar localizações")
    print("5  - Criar tarefa")
    print("6  - Listar tarefas")
    print("7  - Editar tarefa")
    print("8  - Apagar tarefa")
    print("9  - Atribuir tarefa")
    print("10 - Executar tarefa")
    print("11 - Carregar bateria de um robô")
    print("12 - Estado geral da frota")
    print("0  - Sair")
    print("===============================")


def ler_opcao():
    texto = input("Opção: ")
    try:
        opcao = int(texto)
    except ValueError:
        print("Tens de escrever um número do menu.")
        return -1
    else:
        return opcao


def main():
    gestor = GestorFrota()
    # Carrega os dados ao arrancar, para o menu já ter com que trabalhar.
    gestor.carregar_datasets()
    opcao = -1
    while opcao != 0:
        mostrar_menu()
        opcao = ler_opcao()
        if opcao == 1:
            gestor.carregar_datasets()
        elif opcao == 2:
            gestor.listar_robos()
        elif opcao == 3:
            gestor.consultar_robo()
        elif opcao == 4:
            gestor.listar_localizacoes()
        elif opcao == 5:
            gestor.criar_tarefa()
        elif opcao == 6:
            gestor.listar_tarefas()
        elif opcao == 7:
            gestor.editar_tarefa()
        elif opcao == 8:
            gestor.apagar_tarefa()
        elif opcao == 9:
            gestor.atribuir_tarefa()
        elif opcao == 10:
            gestor.executar_tarefa()
        elif opcao == 11:
            gestor.carregar_robo()
        elif opcao == 12:
            gestor.consultar_estado_frota()
        elif opcao == 0:
            print("Até à próxima.")
        elif opcao == -1:
            pass
        else:
            print("Opção inválida. Escolhe um número entre 0 e 12.")


main()
