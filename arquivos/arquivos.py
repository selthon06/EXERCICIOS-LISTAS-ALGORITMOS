import os

ARQ_CLIENTES = "clientes.txt"
ARQ_RECEBIMENTOS = "recebimentos.txt"
ARQ_NOTAS = "notas.txt"
ARQ_PRODUTOS = "produtos.csv"
CAB_PRODUTOS = "codigo;descricao;preco"

#funcoes reaproveitaveis
def garantir_arquivo(caminho, cabecalho=None):
    if not os.path.exists(caminho):
        with open(caminho, "w", encoding="utf-8") as arq:
            if cabecalho:
                arq.write(cabecalho + "\n")


def ler_linhas(caminho, pular_cabecalho=False):
    garantir_arquivo(caminho)
    linhas = []
    with open(caminho, "r", encoding="utf-8") as arq:
        for i, linha in enumerate(arq):
            linha = linha.strip()
            if not linha or (pular_cabecalho and i == 0):
                continue
            linhas.append(linha.split(";"))
    return linhas


def salvar_linhas(caminho, registros, cabecalho=None):
    with open(caminho, "w", encoding="utf-8") as arq:
        if cabecalho:
            arq.write(cabecalho + "\n")
        for campos in registros:
            arq.write(";".join(str(c) for c in campos) + "\n")


def anexar_linha(caminho, campos):
    with open(caminho, "a", encoding="utf-8") as arq:
        arq.write(";".join(str(c) for c in campos) + "\n")


def cliente_existe(cod_cli):
    for campos in ler_linhas(ARQ_CLIENTES):
        if campos and campos[0] == cod_cli:
            return True
    return False


# --- exercicios ---

print("exe 1")
def exe_1():
    open(ARQ_CLIENTES, "w", encoding="utf-8").close()
    open(ARQ_RECEBIMENTOS, "w", encoding="utf-8").close()
    print("arquivos clientes.txt e recebimentos.txt criados.")


print("exe 2")
def exe_2():
    garantir_arquivo(ARQ_CLIENTES)
    cod_cli = input("Cod_Cli: ").strip()
    nome = input("Nome: ").strip()
    endereco = input("Endereco: ").strip()
    fone = input("Fone: ").strip()
    anexar_linha(ARQ_CLIENTES, [cod_cli, nome, endereco, fone])
    print("cliente cadastrado.")


print("exe 3")
def exe_3():
    garantir_arquivo(ARQ_CLIENTES)
    garantir_arquivo(ARQ_RECEBIMENTOS)
    cod_cli = input("Cod_Cli: ").strip()

    if not cliente_existe(cod_cli):
        print("cliente nao encontrado.")
        return

    num_doc = input("Num_doc: ").strip()
    valor_doc = input("Valor_doc: ").strip().replace(",", ".")
    data_emissao = input("Data_Emissao: ").strip()
    data_vencimento = input("Data_Vencimento: ").strip()

    anexar_linha(ARQ_RECEBIMENTOS, [num_doc, valor_doc, data_emissao, data_vencimento, cod_cli])
    print("recebimento incluido.")


print("exe 4")
def exe_4():
    cod_alvo = input("Cod_Cli para excluir: ").strip()
    if not cliente_existe(cod_alvo):
        print("cliente nao encontrado.")
        return

    clientes_restantes = [c for c in ler_linhas(ARQ_CLIENTES) if c[0] != cod_alvo]
    salvar_linhas(ARQ_CLIENTES, clientes_restantes)

    # no arquivo de recebimentos, o Cod_Cli fica no indice 4
    recebimentos_restantes = [r for r in ler_linhas(ARQ_RECEBIMENTOS) if len(r) >= 5 and r[4] != cod_alvo]
    salvar_linhas(ARQ_RECEBIMENTOS, recebimentos_restantes)
    print("cliente e recebimentos excluidos.")


print("exe 5")
def exe_5():
    cod_alvo = input("Cod_Cli para alterar: ").strip()
    clientes = ler_linhas(ARQ_CLIENTES)
    alterou = False

    for cli in clientes:
        if cli and cli[0] == cod_alvo:
            cli[1] = input("novo Nome: ").strip()
            cli[2] = input("novo Endereco: ").strip()
            cli[3] = input("novo Fone: ").strip()
            alterou = True
            break

    if not alterou:
        print("cliente nao encontrado.")
        return

    salvar_linhas(ARQ_CLIENTES, clientes)
    print("cadastro alterado.")


print("exe 6")
def exe_6():
    while True:
        print("\n1. Criar")
        print("2. Incluir")
        print("3. Sair")
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            open(ARQ_NOTAS, "w", encoding="utf-8").close()
            print("arquivo de notas criado.")

        elif opcao == "2":
            garantir_arquivo(ARQ_NOTAS)
            while True:
                numero = input("numero: ").strip()
                nome = input("nome: ").strip()
                nota1 = input("nota1: ").strip().replace(",", ".")
                nota2 = input("nota2: ").strip().replace(",", ".")
                anexar_linha(ARQ_NOTAS, [numero, nome, nota1, nota2])

                resp = input("pressione ENTER para incluir outro ou digite 's' para encerrar: ").strip().lower()
                if resp == "s":
                    break

            input("pressione ENTER para mostrar os registros e medias...")
            for campos in ler_linhas(ARQ_NOTAS):
                if len(campos) == 4:
                    num, nm, n1, n2 = campos
                    media = (float(n1) + float(n2)) / 2
                    print(f"numero: {num} | nome: {nm} | media: {media:.2f}")

        elif opcao == "3":
            break
        else:
            print("opcao invalida.")


print("exe 7")
def exe_7():
    garantir_arquivo(ARQ_PRODUTOS, CAB_PRODUTOS)

    while True:
        print("\n--- CRUD produtos.csv ---")
        print("1 - inserir")
        print("2 - procurar")
        print("3 - atualizar")
        print("4 - remover")
        print("5 - listar")
        print("0 - sair")
        op = input("escolha uma opcao: ").strip()

        if op == "1":
            codigo = input("codigo: ").strip()
            # abre em leitura para buscar se o codigo ja existe
            ja_existe = False
            with open(ARQ_PRODUTOS, "r", encoding="utf-8") as arq:
                for i, linha in enumerate(arq):
                    if i == 0 or not linha.strip():
                        continue
                    if linha.strip().split(";")[0] == codigo:
                        ja_existe = True
                        break

            if ja_existe:
                print("codigo ja existe.")
                continue

            descricao = input("descricao: ").strip()
            preco = input("preco: ").strip().replace(",", ".")
            # abre no modo anexo ('a') sem apagar o que ja existia
            anexar_linha(ARQ_PRODUTOS, [codigo, descricao, preco])
            print("produto inserido.")

        elif op == "2":
            codigo = input("codigo para procurar: ").strip()
            achou = False
            for cod, desc, preco in ler_linhas(ARQ_PRODUTOS, pular_cabecalho=True):
                if cod == codigo:
                    print(f"codigo: {cod} | descricao: {desc} | preco: {preco}")
                    achou = True
                    break
            if not achou:
                print("produto nao encontrado.")

        elif op == "3":
            codigo = input("codigo para atualizar: ").strip()
            produtos = ler_linhas(ARQ_PRODUTOS, pular_cabecalho=True)
            alterou = False
            for prod in produtos:
                if prod[0] == codigo:
                    prod[1] = input("nova descricao: ").strip()
                    prod[2] = input("novo preco: ").strip().replace(",", ".")
                    alterou = True
                    break
            if alterou:
                salvar_linhas(ARQ_PRODUTOS, produtos, CAB_PRODUTOS)
                print("produto atualizado.")
            else:
                print("produto nao encontrado.")

        elif op == "4":
            codigo = input("codigo para remover: ").strip()
            produtos = ler_linhas(ARQ_PRODUTOS, pular_cabecalho=True)
            novos = [p for p in produtos if p[0] != codigo]
            if len(novos) != len(produtos):
                salvar_linhas(ARQ_PRODUTOS, novos, CAB_PRODUTOS)
                print("produto removido.")
            else:
                print("produto nao encontrado.")

        elif op == "5":
            for cod, desc, preco in ler_linhas(ARQ_PRODUTOS, pular_cabecalho=True):
                print(f"codigo: {cod} | descricao: {desc} | preco: {preco}")

        elif op == "0":
            break
        else:
            print("opcao invalida.")


print("exe 8")
def exe_8():
    # relatorio para gerar PDF no github (exemplos com foco em filtragem no pandas)
    relatorio = """# Relatório Prático: Manipulação e Filtragem com Pandas

## 1. Estruturas principais
a biblioteca pandas trabalha com Series (1 coluna) e DataFrame (tabela com linhas e colunas).

## 2. Leitura e inspeção
import pandas as pd
df = pd.read_csv("vendas.csv")
df.head()
df.info()
df.describe()

## 3. Filtragem de dados
df[df["valor"] > 100]
df[df["status"] == "Pago"]
df[(df["status"] == "Pago") & (df["valor"] >= 100)]
df[(df["cidade"] == "Tres Lagoas") | (df["cidade"] == "Campo Grande")]
df[df["categoria"].isin(["Eletronicos", "Livros"])]
df[df["produto"].str.contains("mouse", case=False, na=False)]
df.loc[df["valor"] > 100, ["produto", "valor"]]
df.iloc[0:3, 0:2]

## 4. Manipulação, limpeza e agrupamento
df["total"] = df["qtd"] * df["preco"]
df = df.dropna(subset=["preco"]).drop_duplicates()
df.groupby("categoria")["total"].agg(["count", "sum", "mean"])
"""
    with open("relatorio_pandas.md", "w", encoding="utf-8") as arq:
        arq.write(relatorio)
    print("relatorio_pandas.md gerado para voce salvar/exportar como PDF.")


def menu_principal():
    funcoes = {
        "1": exe_1,
        "2": exe_2,
        "3": exe_3,
        "4": exe_4,
        "5": exe_5,
        "6": exe_6,
        "7": exe_7,
        "8": exe_8,
    }

    while True:
        print("\n=== menu de exercicios ===")
        for i in range(1, 9):
            print(f"{i} - exercicio {i}")
        print("0 - sair")
        escolha = input("qual exercicio deseja rodar? ").strip()

        if escolha == "0":
            break
        elif escolha in funcoes:
            funcoes[escolha]()
        else:
            print("opcao invalida.")


if __name__ == "__main__":
    menu_principal()
