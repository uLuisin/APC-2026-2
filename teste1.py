import matplotlib.pyplot as plt
import pandas as pd
import os


# Lista das 36 RAs do DF na ordem do Anexo 1 (o codigo na PDAD e 5300 + numero)
RAS = [
    "Plano Piloto", "Gama", "Taguatinga", "Brazlandia", "Sobradinho", "Planaltina",
    "Paranoa", "Nucleo Bandeirante", "Ceilandia", "Guara", "Cruzeiro", "Samambaia",
    "Santa Maria", "Sao Sebastiao", "Recanto das Emas", "Lago Sul", "Riacho Fundo", "Lago Norte",
    "Candangolandia", "Aguas Claras", "Riacho Fundo II", "Sudoeste e Octogonal", "Varjao", "Park Way",
    "SCIA", "Sobradinho II", "Jardim Botanico", "Itapoa", "SIA", "Vicente Pires",
    "Fercal", "Sol Nascente / Por do Sol", "Arniqueira", "Arapoanga", "Agua Quente", "Area Rural"
]

# Dicionario com os temas (5 temas escolhidos)
TEMAS = {
    1: "Acesso a internet no domicilio (C05)",
    2: "Acesso a rede geral de esgoto (B14)",
    3: "Renda mensal media por morador (I20+I21+I22+I03)",
    4: "Ocupados no setor publico (I13)",
    5: "Moradores com Ensino Superior ou Pos (H11)"
}

# definimos uma funcao robusta, que limpa o terminal a cada comando
def limpar():
    if os.name == "nt": # estamos num sistema windows "posix" == linux/mac
        os.system("cls")
    else:
        os.system("clear")


def texto_ras_selecionadas(lista_ra):
    if len(lista_ra) == 0:
        return "Nenhuma"
    nomes = []
    for num in lista_ra:
        nomes.append(RAS[num - 1])
    return ", ".join(nomes)


def tela_inicial(tema, lista_ra):
    if tema in TEMAS:
        nome_tema = TEMAS[tema]
    else:
        nome_tema = "Nenhum"
    #nome_tema = TEMAS[tema] if tema in TEMAS else "Nenhum"

    print("Criador: Luis Felipe Alvaro da Graca, Universidade de Brasilia (UnB)\n"
          "-------------------------------------------------------------------------\n"
          "Relatorio grafico comparativo da PDAD 2024\n"
          "Requisitos para impressao: 1 tema e de 2 a 3 RAs selecionadas.\n\n"
          f"Tema atual : {nome_tema}\n"
          f"RAs ({len(lista_ra)}/3)  : {texto_ras_selecionadas(lista_ra)}\n\n"
          "0. Sair\n"
          "1. Selecionar Tema\n"
          "2. Selecionar Regioes Administrativas\n"
          "3. Imprimir Relatorio (PDF)\n"
          "-------------------------------------------------------------------------\n")


def tela_tema(tema_atual):
    while True: # a condicional e simples, o sistema roda ate voce pressionar para sair da tela de selecao
        print("---------------- SELECAO DE TEMA ----------------")
        print("0. Voltar")
        for num, nome in TEMAS.items(): # Faz a impressao de cada opcao sem ter que escrever mais coddigo
            print(f"{num}. {nome}")

        op = input("\nEscolha um tema: ").strip() # strip vai retirar os espacos
        limpar() # nossa funcao para limpar o terminal

        if op == "0": # se escolhermos 0, vamos para a tela inicial
            return tema_atual
        if op.isdigit() and int(op) in TEMAS: # condicional robusta, ".isdigit" e verifica se o inteiro pertence a lista 
                                              # disponivel, se nao for, retorna erro.
            print(f"Tema selecionado: {TEMAS[int(op)]}\n")
            return int(op)

        print("ERRO! Digite um numero de 0 a 5.\n") 


def tela_RA(lista_ra):
    while True: # a condicional e simples, o sistema roda ate voce pressionar para sair da tela de selecao
        print("---------------- SELECAO DE REGIOES ADMINISTRATIVAS (2 a 3 RAs) ----------------")
        print(f"Selecionadas ({len(lista_ra)}/3): {texto_ras_selecionadas(lista_ra)}\n")
                            # tamanho do vetor (lista)         # imprime as RAs da lista, se a lista estiver vazia
                                                               # imprime "nenhum"
        for i in range(1, 19):
            print(f"{i:2d}. {RAS[i - 1]:<26} | {i + 18:2d}. {RAS[i + 17]}") # seleciona as RAS (page 1)
            # o laco for nos permite imprimir com facilidade a nossa lista par de opcoes

        print("\n 0. Voltar   |   99. Limpar selecao")
        op = input("\nDigite o numero da RA: ").strip()
        limpar()

        if not op.isdigit():
            print("ERRO! Digite apenas numeros.\n")
            continue

        num = int(op)
        if num == 0:
            return lista_ra
        elif num == 99:
            lista_ra.clear()
            print("Lista de RAs limpa.\n")
        elif num < 1 or num > 36:
            print("ERRO! Escolha um numero de 1 a 36.\n")
        elif num in lista_ra:
            print(f"{RAS[num - 1]} ja foi selecionada.\n")
        elif len(lista_ra) == 3:
            print("Limite de 3 RAs atingido. Digite 99 para limpar ou 0 para voltar.\n")
        else:
            lista_ra.append(num)
            print(f"RA adicionada: {RAS[num - 1]}\n")


def tela_impressao(tema, lista_ra):
    if tema not in TEMAS or len(lista_ra) < 2:
        print("ERRO! Selecione 1 tema e pelo menos 2 RAs antes de imprimir.\n")
        return

    # Carrega apenas a base necessaria para o tema escolhido
    arquivo = "domicilios.csv" if tema in [1, 2] else "moradores.csv"
    df = pd.read_csv(arquivo, sep=";")

    nomes_ra = []
    valores = []

    for num_ra in lista_ra:
        codigo_pdad = 5300 + num_ra
        nomes_ra.append(RAS[num_ra - 1])
        dados_ra = df[df["localidade"] == codigo_pdad]

        if tema == 1:
            validos = dados_ra[dados_ra["C05"] != 88888]["C05"]
            valor = validos.isin([1, 2]).mean() * 100
        elif tema == 2:
            validos = dados_ra[dados_ra["B14"] != 88888]["B14"]
            valor = (validos == 1).mean() * 100
        elif tema == 3:
            colunas = ["I20", "I21", "I22_1", "I22_2", "I03_1_1", "I03_2_1"]
            renda = dados_ra[colunas].replace([77777, 88888, 99999], 0).sum(axis=1)
            valor = renda[renda > 0].mean()
        elif tema == 4:
            validos = dados_ra[~dados_ra["I13"].isin([88888, 99999])]["I13"]
            valor = (validos == 1).mean() * 100
        elif tema == 5:
            validos = dados_ra[~dados_ra["H11"].isin([88888, 99999])]["H11"]
            valor = validos.isin([14, 15, 16, 17]).mean() * 100

        valores.append(valor)

    # Monta o grafico de barras e salva o relatorio em PDF
    agora = pd.Timestamp.now()
    data_exec = agora.strftime("%d/%m/%Y %H:%M")
    data_arq = agora.strftime("%Y-%m-%d")

    fig, ax = plt.subplots(figsize=(9, 6.5))
    plt.subplots_adjust(top=0.74, bottom=0.18)

    cores = ["darkblue", "darkgreen", "orange"]
    ax.bar(nomes_ra, valores, color=cores[:len(nomes_ra)], width=0.5)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.set_xlabel("Regiao Administrativa")

    if tema == 3:
        ax.set_ylabel("Renda Media Mensal (R$)")
        ax.set_ylim(0, max(valores) * 1.2)
    else:
        ax.set_ylabel("Percentual (%)")
        ax.set_ylim(0, 115)

    # Escreve o valor em cima de cada barra
    for i in range(len(valores)):
        if tema == 3:
            texto = f"R$ {valores[i]:.2f}"
            altura_texto = valores[i] + (max(valores) * 0.03)
        else:
            texto = f"{valores[i]:.1f}%"
            altura_texto = valores[i] + 2
        ax.text(i, altura_texto, texto, ha="center", fontweight="bold")

    # Cabecalho e rodape exigidos para o PDF
    texto_ras = ", ".join(nomes_ra)
    fig.text(0.5, 0.95, "SISTEMA COMPARATIVO DA PDAD 2024", ha="center", fontsize=13, fontweight="bold")
    fig.text(0.5, 0.90, "Autor: Luis Felipe Alvaro da Graca - UnB", ha="center", fontsize=10)
    fig.text(0.5, 0.86, f"Desenvolvido em: Dezembro de 2026  |  Execucao: {data_exec}", ha="center", fontsize=9)
    fig.text(0.5, 0.81, f"Tema: {TEMAS[tema]}", ha="center", fontsize=10, fontweight="bold")
    fig.text(0.5, 0.04, f"Grafico. Comparacao de {TEMAS[tema]} entre {texto_ras} (PDAD 2024).",
             ha="center", fontsize=9, style="italic")

    ras_arq = "_".join(nomes_ra).replace(" ", "_").replace("/", "")
    nome_pdf = f"relatorio_tema{tema}_{ras_arq}_{data_arq}.pdf"
    plt.savefig(nome_pdf)
    plt.close()

    print(f"Relatorio salvo com sucesso: {nome_pdf}\n")


# Loop principal do programa
tema_selecionado = None
lista_RA = []
selecao = -1

while selecao != 0:
    tela_inicial(tema_selecionado, lista_RA)
    entrada = input("Selecione uma opcao: ").strip()
    limpar()

    if not entrada.isdigit() or int(entrada) not in [0, 1, 2, 3]:
        print("ERRO! Opcao indisponivel. Digite 0, 1, 2 ou 3.\n")
        continue

    selecao = int(entrada)

    if selecao == 0:
        print("Voce saiu do sistema. Obrigado por utilizar!\n"
              "Criador: Luis Felipe Alvaro da Graca, UnB | Professor: Jorge Henrique")
    elif selecao == 1:
        tema_selecionado = tela_tema(tema_selecionado)
    elif selecao == 2:
        lista_RA = tela_RA(lista_RA)
    elif selecao == 3:
        tela_impressao(tema_selecionado, lista_RA)
