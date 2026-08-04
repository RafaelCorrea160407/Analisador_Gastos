def formatar_moeda(valor: float) -> str:
    """
    Formata um número para o padrão monetário brasileiro.

    Exemplo:
    19880.5 -> R$ 19.880,50
    """
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_percentual(valor: float) -> str:
    """
    Formata um percentual.

    Exemplo:
    38.9145 -> 38,91%
    """
    return f"{valor:.2f}%".replace(".", ",")


def formatar_dataframe(df):
    """
    Remove excesso de casas decimais de DataFrames e Series.
    """
    return df.round(2)