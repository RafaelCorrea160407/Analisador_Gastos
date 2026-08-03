import pandas as pd

def calcular_receita(df):
    return df.loc[df["Tipo"] == "Receita", "Valor"].sum(skipna=True)

def calcular_despesa(df):
    return df.loc[df["Tipo"] == "Despesa", "Valor"].sum(skipna=True)

def calcular_saldo(df):
    return calcular_receita - calcular_despesa

def calcular_Receita_mensal(df):
    
   
    