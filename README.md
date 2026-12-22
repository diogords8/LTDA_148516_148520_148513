# RoboFleet

![RoboFleet](banner.svg)

Aplicação de consola em Python para gerir e simular uma frota de robôs móveis autónomos.
Projeto final de Fundamentos de Programação, 2026/2027, 1.º semestre (Iscte).

## Como executar

Na pasta principal do projeto:

```
python src/main.py
```

Os dados são carregados automaticamente ao arrancar.

## Funcionalidades

| Opção | Ação |
|---|---|
| 1 | Carregar os dados dos CSV |
| 2 | Listar robôs |
| 3 | Consultar um robô |
| 4 | Listar localizações |
| 5 | Criar tarefa |
| 6 | Listar tarefas |
| 7 | Editar tarefa |
| 8 | Apagar tarefa |
| 9 | Atribuir tarefa a um robô |
| 10 | Executar tarefa |
| 11 | Carregar a bateria de um robô |
| 12 | Consultar o estado da frota |
| 0 | Sair |

## Regras principais

- Só se atribui uma tarefa pendente a um robô disponível com pelo menos 25% de bateria.
- Ao executar uma tarefa, o consumo é a distância do destino à base multiplicada por 0,2.
- Só se editam tarefas pendentes ou atribuídas.
- Só se apagam tarefas pendentes ou canceladas.

## Estrutura

```
src/
  main.py          menu e ciclo principal
  gestorFrota.py   listas e regras da frota
  gestorDados.py   leitura e validação dos CSV
  robo.py          classe Robo
  tarefa.py        classe Tarefa
  localizacao.py   classe Localizacao
  meta.py          constantes e funções auxiliares
data/
  robots.csv
  locations.csv
  tasks.csv
```
