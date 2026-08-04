from validacao import (
    normalizar_colunas,
    validar_colunas_obrigatorias,
    validar_colunas_duplicadas,
    validar_data,
    validar_descricao,
    validar_categoria,
    validar_tipo,
    validar_valor,
)


def validar_planilha(planilha_df):
    """
    Executa todas as validações da planilha.

    Retorna:
        True  -> se a planilha estiver válida.
        False -> caso exista qualquer erro.
    """

    # ============================================================
    #                 NORMALIZAÇÃO DA PLANILHA
    # ============================================================

    normalizar_colunas(planilha_df)

    houve_erros = False

    # ============================================================
    #              VALIDAÇÃO DAS COLUNAS OBRIGATÓRIAS
    # ============================================================

    faltantes = validar_colunas_obrigatorias(planilha_df)

    if faltantes:
        houve_erros = True

        print("\nA planilha está incompleta.")
        print("As seguintes colunas obrigatórias estão ausentes:\n")

        for coluna in faltantes:
            print(f"- {coluna}")

    # ============================================================
    #               VALIDAÇÃO DE COLUNAS DUPLICADAS
    # ============================================================

    duplicadas = validar_colunas_duplicadas(planilha_df)

    if duplicadas:
        houve_erros = True

        print("\nA planilha possui as seguintes colunas duplicadas:\n")

        for coluna in duplicadas:
            print(f"- {coluna}")

    # ============================================================
    #                    VALIDAÇÃO DA DATA
    # ============================================================

    datas_invalidas = validar_data(planilha_df)

    if datas_invalidas:
        houve_erros = True

        print("\nA planilha possui as seguintes datas inválidas:\n")

        for linha, valor in datas_invalidas:
            print(f"- Linha {linha}: {valor}")

    # ============================================================
    #                 VALIDAÇÃO DA DESCRIÇÃO
    # ============================================================

    descricoes_invalidas = validar_descricao(planilha_df)

    if descricoes_invalidas:
        houve_erros = True

        print("\nA planilha possui as seguintes descrições inválidas:\n")

        for linha, valor in descricoes_invalidas:
            print(f"- Linha {linha}: {valor}")

    # ============================================================
    #                 VALIDAÇÃO DA CATEGORIA
    # ============================================================

    categorias_invalidas = validar_categoria(planilha_df)

    if categorias_invalidas:
        houve_erros = True

        print("\nA planilha possui as seguintes categorias inválidas:\n")

        for linha, valor in categorias_invalidas:
            print(f"- Linha {linha}: {valor}")

    # ============================================================
    #                    VALIDAÇÃO DO TIPO
    # ============================================================

    tipos_invalidos = validar_tipo(planilha_df)

    if tipos_invalidos:
        houve_erros = True

        print("\nA planilha possui os seguintes tipos inválidos:\n")

        for linha, valor in tipos_invalidos:
            print(f"- Linha {linha}: {valor}")

    # ============================================================
    #                    VALIDAÇÃO DO VALOR
    # ============================================================

    valores_invalidos = validar_valor(planilha_df)

    if valores_invalidos:
        houve_erros = True

        print("\nA planilha possui os seguintes valores inválidos:\n")

        for linha, valor in valores_invalidos:
            print(f"- Linha {linha}: {valor}")

    # ============================================================
    #                    RESULTADO FINAL
    # ============================================================

    if houve_erros:
        print("\nForam encontrados erros na planilha.")
        print("Corrija os problemas acima e execute o programa novamente.")
        return False

    print("\n✅ Todas as validações foram concluídas com sucesso!")

    return True