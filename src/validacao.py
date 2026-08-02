import pandas as pd
from datetime import datetime

COLUNAS_OBRIGATORIAS = ["Data", "Descrição", "Categoria", "Tipo", "Valor"]
FORMATOS_DATAS = [ "%Y-%m-%d","%d/%m/%Y","%d-%m-%Y","%Y/%m/%d",]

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

def validar_colunas_duplicadas(planilha_df):
    colunas_duplicadas = []
    colunas_vistas = []
    for coluna in planilha_df.columns:
        if coluna in colunas_vistas:
            colunas_duplicadas.append(coluna)
        else:
            colunas_vistas.append(coluna)    
            
    return colunas_duplicadas

def validar_data(planilha_df):
    """
    Valida a coluna 'Data', normalizando todas as datas válidas
    para o formato DD/MM/AAAA e retornando as datas inválidas.
    """
    datas_invalida = []

    for indice, valor in enumerate(planilha_df["Data"]):
        converteu = False
        if pd.isna(valor): #Verifica se ta NaN
            datas_invalida.append((indice + 1, valor))
            continue

        if valor == "": #Verifica se ta vazio
            datas_invalida.append((indice + 1, valor))
            continue

        for formato in FORMATOS_DATAS: #verifica se dá pra formatar a data

            try:
                data_entrada = datetime.strptime(valor , formato)
                converteu = True
                data_normalizada = data_entrada.strftime("%d-%m-%Y")
                planilha_df.loc[indice , "Data"] = data_normalizada
                break

            except ValueError:
                pass

        if not converteu:
            datas_invalida.append((indice + 1, valor))  #guarda as datas invalidas em uma lista 

    return datas_invalida    





