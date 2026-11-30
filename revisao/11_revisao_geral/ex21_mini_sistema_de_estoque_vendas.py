import os
import time
from collections import Counter


def limpar_tela(segundos=2):
    time.sleep(segundos)
    os.system("cls")


def cabecalho():
    print("=" * 38)
    print(f"| {'ESTOQUE DE VENDAS':^34} |")
    print("=" * 38)
    print(f"| {'[1] CADASTRAR':<32} |")
    print(f"| {'[2] VENDER':<32} |")
    print(f"| {'[3] RELATÓRIO':<32} |")
    print(f"| {'[4] MAIS VENDIDOS':<32} |")
    print(f"| {'[0] SAIR':<32} |")
    print("=" * 38)


def cadastrar(nome_produto: str, preco_produto: float, quantidade_produto: int):
    nome_produto = nome_produto.lower()
    if nome_produto not in produtos:
        produtos[nome_produto] = {
            "preco": preco_produto,
            "qtd": quantidade_produto,
        }
    else:
        produtos[nome_produto]["qtd"] += quantidade_produto
    print(
        f"{nome_produto.title()}: {produtos[nome_produto]['qtd']} unidade(s) em estoque"
    )


def vender(nome_produto: str, quantidade_venda: int):
    nome_produto = nome_produto.lower()
    if nome_produto not in produtos:
        print("Este produto não está cadastrado.")
    elif quantidade_venda > produtos[nome_produto]["qtd"]:
        print(f"Estoque insuficiente! Disponível: {produtos[nome_produto]['qtd']}")
    else:
        produtos[nome_produto]["qtd"] -= quantidade_venda
        total = produtos[nome_produto]["preco"] * quantidade_venda
        vendas.append((nome_produto, quantidade_venda, total))
        print(f"Venda registrada: R$ {total:.2f}")


def relatorio():
    valor_estoque = 0

    print(f"{'PRODUTO':<14} {'PREÇO'} {'QTD'}")
    for nome_produto, dados in sorted(produtos.items()):
        preco = dados["preco"]
        qtd = dados["qtd"]
        valor_estoque += qtd * preco
        print(f"{nome_produto.title():<14} {preco:>6.2f} {qtd:>4}")

    print(f"Valor em estoque: R$ {valor_estoque:.2f}")
    print(
        f"Estoque baixo: {[nome.title() for nome, dados in produtos.items() if dados['qtd'] <= 3]}"
    )
    total_vendido = sum(total for *_, total in vendas)
    print(f"Total vendido: R$ {total_vendido:.2f}")


def mais_vendidos():
    contagem = Counter()
    for nome_produto, qtd, _ in vendas:
        contagem[nome_produto] += qtd

    for i, (produto, total_qtd) in enumerate(contagem.most_common(2), start=1):
        print(f"{i}º {produto.title()}: {total_qtd} unidade(s)")


produtos = {}
vendas = []
while True:
    cabecalho()
    opcao = int(input("Opção: "))

    match opcao:
        case 1:
            nome = input("Produto: ")
            preco = float(input("Preço: R$ "))
            qtd = int(input("Quantidade: "))

            cadastrar(nome, preco, qtd)
        case 2:
            nome = input("Produto: ")
            qtd = int(input("Quantidade: "))

            vender(nome, qtd)
        case 3:
            relatorio()
        case 4:
            mais_vendidos()
        case 0:
            break
        case _:
            print("Opção inválida")

    limpar_tela()
