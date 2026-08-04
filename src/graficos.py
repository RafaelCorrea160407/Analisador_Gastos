import os
import matplotlib.pyplot as plt


PASTA_GRAFICOS = "graficos"


def criar_pasta():
    """
    Cria a pasta onde os gráficos serão salvos.
    """
    os.makedirs(PASTA_GRAFICOS, exist_ok=True)


def grafico_receita_despesa(receita_mensal, despesa_mensal):
    """
    Gera um gráfico de barras comparando receitas e despesas por mês.
    """

    criar_pasta()

    meses = receita_mensal.index
    posicoes = range(len(meses))
    largura = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [x - largura / 2 for x in posicoes],
        receita_mensal.values,
        width=largura,
        label="Receitas"
    )

    plt.bar(
        [x + largura / 2 for x in posicoes],
        despesa_mensal.values,
        width=largura,
        label="Despesas"
    )

    plt.xticks(posicoes, meses)

    plt.title("Receitas x Despesas por Mês")
    plt.xlabel("Mês")
    plt.ylabel("Valor (R$)")
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "graficos/receita_despesa.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def grafico_gastos_categoria(gastos_categoria):
    """
    Gera um gráfico de pizza com os gastos por categoria.
    """

    criar_pasta()

    plt.figure(figsize=(8, 8))

    plt.pie(
        gastos_categoria.values,
        labels=gastos_categoria.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Distribuição dos Gastos por Categoria")

    plt.tight_layout()

    plt.savefig(
        "graficos/gastos_categoria.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def grafico_saldo(saldo_mensal):
    """
    Gera um gráfico de linha mostrando a evolução do saldo mensal.
    """

    criar_pasta()

    plt.figure(figsize=(10, 5))

    plt.plot(
        saldo_mensal.index,
        saldo_mensal.values,
        marker="o",
        linewidth=2
    )

    plt.title("Evolução do Saldo Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Saldo (R$)")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "graficos/saldo_mensal.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def grafico_taxa_economia(receita, despesa, saldo):
    """
    Gera um gráfico de rosca mostrando
    quanto da receita foi gasto e quanto foi economizado.
    """

    criar_pasta()

    plt.figure(figsize=(7, 7))

    valores = [despesa, saldo]

    labels = [
        "Despesas",
        "Economia"
    ]

    plt.pie(
        valores,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={
            "width": 0.45
        }
    )

    plt.title("Taxa de Economia")

    plt.tight_layout()

    plt.savefig(
        "graficos/taxa_economia.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


def gerar_graficos(resultados):
    """
    Gera todos os gráficos do projeto.
    """

    grafico_receita_despesa(
        resultados["receita_mensal"],
        resultados["despesa_mensal"]
    )

    grafico_gastos_categoria(
        resultados["gastos_categoria"]
    )

    grafico_saldo(
        resultados["saldo_mensal"]
    )

    grafico_taxa_economia(
        resultados["receita"],
        resultados["despesa"],
        resultados["saldo"]
    )

    print("\n✅ Todos os gráficos foram gerados com sucesso!")