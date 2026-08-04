from analise import (
    calcular_receita,
    calcular_despesa,
    calcular_saldo,
    calcular_receita_mensal,
    calcular_despesa_mensal,
    calcular_saldo_mensal,
    calcular_media_receita_mensal,
    calcular_media_gastos_mensal,
    movimentacoes_mensal,
    ticket_medio,
    taxa_economia,
    gasto_por_categoria,
    percentual_gasto_por_categoria,
    categoria_maior_gasto,
    categoria_menor_gasto,
    calcular_mes_maior_receita,
    calcular_mes_menor_receita,
    calcular_mes_maior_gasto,
    calcular_mes_menor_gasto,
    calcular_categoria_maior_gasto_mensal,
    top_cinco_despesas,
    top_cinco_receitas,
)


def gerar_relatorio(df):

    # ============================================================
    #                     ANÁLISES GERAIS
    # ============================================================

    receita = calcular_receita(df)
    despesa = calcular_despesa(df)
    saldo = calcular_saldo(df)
    economia = taxa_economia(df)

    # ============================================================
    #                    ANÁLISES MENSAIS
    # ============================================================

    receita_mensal = calcular_receita_mensal(df)
    despesa_mensal = calcular_despesa_mensal(df)
    saldo_mensal = calcular_saldo_mensal(df)

    media_receita = calcular_media_receita_mensal(df)
    media_despesa = calcular_media_gastos_mensal(df)

    movimentacoes = movimentacoes_mensal(df)

    mes_maior_receita = calcular_mes_maior_receita(df)
    mes_menor_receita = calcular_mes_menor_receita(df)

    mes_maior_gasto = calcular_mes_maior_gasto(df)
    mes_menor_gasto = calcular_mes_menor_gasto(df)

    categoria_maior_mes = calcular_categoria_maior_gasto_mensal(df)

    # ============================================================
    #                  ANÁLISES POR CATEGORIA
    # ============================================================

    gastos_categoria = gasto_por_categoria(df)
    percentual_categoria = percentual_gasto_por_categoria(df)

    categoria_maior = categoria_maior_gasto(df)
    categoria_menor = categoria_menor_gasto(df)

    # ============================================================
    #                    OUTRAS ANÁLISES
    # ============================================================

    ticket = ticket_medio(df)

    top5_despesas = top_cinco_despesas(df)
    top5_receitas = top_cinco_receitas(df)

    # ============================================================
    #                        RELATÓRIO
    # ============================================================

    print("=" * 60)
    print("               RELATÓRIO FINANCEIRO")
    print("=" * 60)

    print("\n📊 RESUMO GERAL")
    print("-" * 60)
    print(f"Receita Total............. R$ {receita:.2f}")
    print(f"Despesa Total............. R$ {despesa:.2f}")
    print(f"Saldo..................... R$ {saldo:.2f}")
    print(f"Taxa de Economia.......... {economia:.2f}%")

    print("\n📅 ANÁLISE MENSAL")
    print("-" * 60)
    print(f"Média Receita Mensal...... R$ {media_receita:.2f}")
    print(f"Média Despesa Mensal...... R$ {media_despesa:.2f}")
    print(f"Mês Maior Receita......... {mes_maior_receita}")
    print(f"Mês Menor Receita......... {mes_menor_receita}")
    print(f"Mês Maior Gasto........... {mes_maior_gasto}")
    print(f"Mês Menor Gasto........... {mes_menor_gasto}")

    print("\nReceita por mês")
    print(receita_mensal.round(2))

    print("\nDespesa por mês")
    print(despesa_mensal.round(2))

    print("\nSaldo por mês")
    print(saldo_mensal.round(2))

    print("\nMovimentações por mês")
    print(movimentacoes)

    print("\n🏷 GASTOS POR CATEGORIA")
    print("-" * 60)
    print(gastos_categoria.round(2))

    print("\nPercentual por categoria")
    print(percentual_categoria.round(2))

    print(f"\nMaior categoria.......... {categoria_maior}")
    print(f"Menor categoria.......... {categoria_menor}")

    print("\nCategoria com maior gasto em cada mês")
    print(categoria_maior_mes)

    print("\nOUTROS INDICADORES")
    print("-" * 60)
    print(f"Ticket Médio............. R$ {ticket:.2f}")

    print("\nTOP 5 DESPESAS")
    print("-" * 60)
    print(top5_despesas)

    print("\nTOP 5 RECEITAS")
    print("-" * 60)
    print(top5_receitas)

    print("\n" + "=" * 60)
    print("           FIM DO RELATÓRIO")
    print("=" * 60)