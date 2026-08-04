import pandas as pd

def preparar_dados(df: pd.DataFrame):
    """
    Converte a coluna Data para datetime e cria a coluna MesAno,
    utilizada nas análises mensais.
    """
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y")
    df["MesAno"] = df["Data"].dt.strftime("%m/%Y")

def calcular_receita(df: pd.DataFrame):
    receita = df.loc[df["Tipo"] == "Receita", "Valor"].sum()
    return receita
def calcular_despesa(df:pd.DataFrame):
    despesa = df.loc[df["Tipo"] == "Despesa", "Valor"].sum()
    return despesa
def calcular_saldo(df: pd.DataFrame):
    saldo = calcular_receita(df) - calcular_despesa(df)
    return saldo
def calcular_receita_mensal(df: pd.DataFrame):
    return df.loc[df["Tipo"] == "Receita", "Valor"].groupby(df["MesAno"]).sum()

def calcular_despesa_mensal(df:pd.DataFrame):
    return df.loc[df["Tipo"] == "Despesa", "Valor"].groupby(df["MesAno"]).sum()

def calcular_media_gastos_mensal(df:pd.DataFrame):
    return calcular_despesa_mensal(df).mean()

def calcular_media_receita_mensal(df: pd.DataFrame):
    return calcular_receita_mensal(df).mean()

def movimentacoes_mensal(df: pd.DataFrame):
    return df.groupby("MesAno").size()

def ticket_medio(df:pd.DataFrame):
    return df.loc[df["Tipo"] == "Despesa", "Valor"].mean()

def taxa_economia(df:pd.DataFrame):
    if calcular_receita(df) == 0:
        taxa = 0
    else:
        taxa = calcular_saldo(df) / calcular_receita(df) * 100
    return taxa 

def gasto_por_categoria(df:pd.DataFrame):
    return df.loc[df["Tipo"] == "Despesa", "Valor"].groupby(df["Categoria"]).sum()

def receita_por_categoria(df:pd.DataFrame):
    return df.loc[df["Tipo"] == "Receita", "Valor"].groupby(df["Categoria"]).sum()

def percentual_gasto_por_categoria(df:pd.DataFrame):
    return (gasto_por_categoria(df) / calcular_despesa(df)) * 100 

def categoria_maior_gasto(df:pd.DataFrame):
    return gasto_por_categoria(df).idxmax()

def categoria_menor_gasto(df:pd.DataFrame):
    return gasto_por_categoria(df).idxmin()

def calcular_saldo_mensal(df:pd.DataFrame):
    return calcular_receita_mensal(df) - calcular_despesa_mensal(df)

def calcular_mes_maior_gasto(df: pd.DataFrame):
    return calcular_despesa_mensal(df).idxmax()

def calcular_mes_maior_receita(df: pd.DataFrame):
    return calcular_receita_mensal(df).idxmax()

def calcular_mes_menor_gasto(df: pd.DataFrame):
    return calcular_despesa_mensal(df).idxmin()


def calcular_mes_menor_receita(df: pd.DataFrame):
    return calcular_receita_mensal(df).idxmin()

def calcular_maior_gasto_mensal(df:pd.DataFrame):
    return categoria_maior_gasto(df).groupby("MesAno")

def calcular_categoria_maior_gasto_mensal(df: pd.DataFrame):
    gastos = (
        df.loc[df["Tipo"] == "Despesa"]
          .groupby(["MesAno", "Categoria"])["Valor"]
          .sum()
    )

    return gastos.groupby(level=0).idxmax()

def top_cinco_despesas(df: pd.DataFrame):
    return (
        df.loc[df["Tipo"] == "Despesa"]
          .nlargest(5, "Valor")
    )


def top_cinco_receitas(df: pd.DataFrame):
    return (
        df.loc[df["Tipo"] == "Receita"]
          .nlargest(5, "Valor")
    )    


  
    