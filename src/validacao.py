import pandas as pd

COLUNAS_OBRIGATORIAS = ["Data", "Descrição", "Categoria", "Tipo", "Valor"]

def normalizar_colunas(planilha_df):
    lista = []
    for coluna in planilha_df.columns:
        colunas_normalizadas = coluna.strip().capitalize()
        lista.append(colunas_normalizadas)
    planilha_df.columns = lista
    return planilha_df

def validar_colunas_obrigatorias(planilha_df):
    faltantes = []
    for colunas_normalizadas in COLUNAS_OBRIGATORIAS:
        if colunas_normalizadas not in planilha_df.columns:
            faltantes.append(colunas_normalizadas)
    return faltantes
