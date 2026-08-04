from analise import *
from graficos import gerar_graficos
from pdf import gerar_pdf


def coletar_analises(df):

    resultados = {

        "receita": calcular_receita(df),
        "despesa": calcular_despesa(df),
        "saldo": calcular_saldo(df),
        "taxa_economia": taxa_economia(df),

        "receita_mensal": calcular_receita_mensal(df),
        "despesa_mensal": calcular_despesa_mensal(df),
        "saldo_mensal": calcular_saldo_mensal(df),

        "media_receita": calcular_media_receita_mensal(df),
        "media_despesa": calcular_media_gastos_mensal(df),

        "movimentacoes": movimentacoes_mensal(df),

        "mes_maior_receita": calcular_mes_maior_receita(df),
        "mes_menor_receita": calcular_mes_menor_receita(df),

        "mes_maior_gasto": calcular_mes_maior_gasto(df),
        "mes_menor_gasto": calcular_mes_menor_gasto(df),

        "categoria_maior_mes": calcular_categoria_maior_gasto_mensal(df),

        "gastos_categoria": gasto_por_categoria(df),
        "percentual_categoria": percentual_gasto_por_categoria(df),

        "categoria_maior": categoria_maior_gasto(df),
        "categoria_menor": categoria_menor_gasto(df),

        "ticket": ticket_medio(df),

        "top5_despesas": top_cinco_despesas(df),
        "top5_receitas": top_cinco_receitas(df),
    }

    return resultados

def gerar_relatorio_terminal(resultados):

    print("=" * 60)
    print("           RELATÓRIO FINANCEIRO")
    print("=" * 60)

    print(f"Receita: {resultados['receita']}")
    print(f"Despesa: {resultados['despesa']}")
    print(f"Saldo: {resultados['saldo']}")

def gerar_relatorios(df):

    resultados = coletar_analises(df)

    gerar_relatorio_terminal(resultados)

    gerar_graficos(resultados)

    gerar_pdf(resultados)