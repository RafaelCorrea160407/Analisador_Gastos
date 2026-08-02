import pandas as pd
from datetime import datetime

# ============================================================
#                       CONSTANTES
# ============================================================

# Colunas obrigatórias para que a planilha seja considerada válida.
COLUNAS_OBRIGATORIAS = ["Data", "Descrição", "Categoria", "Tipo", "Valor"]

# Formatos de data aceitos pelo sistema.
FORMATOS_DATAS = [
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%d-%m-%Y",
    "%Y/%m/%d",
]

# Categorias permitidas pelo sistema.
CATEGORIAS_VALIDAS = {
    "Alimentação",
    "Transporte",
    "Moradia",
    "Lazer",
    "Saúde",
    "Educação",
    "Renda",
    "Investimentos",
    "Assinaturas",
    "Impostos",
    "Outros",
}

# Tipos de movimentação aceitos.
TIPOS_VALIDOS = {"Receita", "Despesa"}


# ============================================================
#              VALIDAÇÃO DA ESTRUTURA DA PLANILHA
# ============================================================

def normalizar_colunas(planilha_df):
    """
    Remove espaços extras e padroniza os nomes das colunas
    para facilitar as validações seguintes.
    """
    lista = []

    for coluna in planilha_df.columns:
        colunas_normalizadas = coluna.strip().capitalize()
        lista.append(colunas_normalizadas)

    planilha_df.columns = lista

    return planilha_df


def validar_colunas_obrigatorias(planilha_df):
    """
    Verifica se todas as colunas obrigatórias estão presentes
    na planilha.
    """
    faltantes = []

    for colunas_normalizadas in COLUNAS_OBRIGATORIAS:
        if colunas_normalizadas not in planilha_df.columns:
            faltantes.append(colunas_normalizadas)

    return faltantes


def validar_colunas_duplicadas(planilha_df):
    """
    Identifica colunas duplicadas na planilha.
    """
    colunas_duplicadas = []
    colunas_vistas = []

    for coluna in planilha_df.columns:
        if coluna in colunas_vistas:
            colunas_duplicadas.append(coluna)
        else:
            colunas_vistas.append(coluna)

    return colunas_duplicadas


# ============================================================
#                 VALIDAÇÃO DAS COLUNAS
# ============================================================

def validar_data(planilha_df):
    """
    Valida a coluna 'Data'.

    Regras:
    - Não pode ser NaN.
    - Não pode estar vazia.
    - Deve estar em um dos formatos aceitos.
    - Todas as datas válidas são normalizadas para DD/MM/AAAA.

    Retorna:
        list: Lista de tuplas (linha, valor) contendo as datas inválidas.
    """

    datas_invalida = []

    for indice, valor in enumerate(planilha_df["Data"]):

        converteu = False

        # Verifica se a célula está vazia (NaN).
        if pd.isna(valor):
            datas_invalida.append((indice + 1, valor))
            continue

        # Verifica se a célula contém uma string vazia.
        if valor == "":
            datas_invalida.append((indice + 1, valor))
            continue

        # Tenta converter utilizando todos os formatos permitidos.
        for formato in FORMATOS_DATAS:

            try:
                data_entrada = datetime.strptime(valor, formato)

                converteu = True

                # Padroniza todas as datas para o mesmo formato.
                data_normalizada = data_entrada.strftime("%d/%m/%Y")

                planilha_df.loc[indice, "Data"] = data_normalizada

                break

            except ValueError:
                # Tenta o próximo formato.
                pass

        # Caso nenhum formato seja aceito, registra a data como inválida.
        if not converteu:
            datas_invalida.append((indice + 1, valor))

    return datas_invalida


def validar_descricao(planilha_df):
    """
    Valida a coluna 'Descrição'.

    Regras:
    - Não pode ser NaN.
    - Não pode estar vazia.
    - Remove espaços extras no início e no fim.
    """

    descricoes_invalidas = []

    for indice, valor in enumerate(planilha_df["Descrição"]):

        if pd.isna(valor):
            descricoes_invalidas.append((indice + 1, valor))
            continue

        # Remove espaços desnecessários.
        valor = valor.strip()

        if valor == "":
            descricoes_invalidas.append((indice + 1, valor))
            continue

        planilha_df.loc[indice, "Descrição"] = valor

    return descricoes_invalidas


def validar_categoria(planilha_df):
    """
    Valida a coluna 'Categoria'.

    Regras:
    - Não pode ser NaN.
    - Não pode estar vazia.
    - Remove espaços extras.
    - Padroniza a escrita.
    - Aceita apenas categorias cadastradas no sistema.
    """

    categorias_invalidas = []

    for indice, valor in enumerate(planilha_df["Categoria"]):

        if pd.isna(valor):
            categorias_invalidas.append((indice + 1, valor))
            continue

        valor = valor.strip().capitalize()

        if valor == "":
            categorias_invalidas.append((indice + 1, valor))
            continue

        if valor not in CATEGORIAS_VALIDAS:
            categorias_invalidas.append((indice + 1, valor))
            continue

        planilha_df.loc[indice, "Categoria"] = valor

    return categorias_invalidas


def validar_tipo(planilha_df):
    """
    Valida a coluna 'Tipo'.

    Regras:
    - Não pode ser NaN.
    - Não pode estar vazia.
    - Remove espaços extras.
    - Padroniza a escrita.
    - Aceita apenas os tipos cadastrados.
    """

    tipos_invalidos = []

    for indice, valor in enumerate(planilha_df["Tipo"]):

        if pd.isna(valor):
            tipos_invalidos.append((indice + 1, valor))
            continue

        valor = valor.strip().capitalize()

        if valor == "":
            tipos_invalidos.append((indice + 1, valor))
            continue

        if valor not in TIPOS_VALIDOS:
            tipos_invalidos.append((indice + 1, valor))
            continue

        planilha_df.loc[indice, "Tipo"] = valor

    return tipos_invalidos


def validar_valor(planilha_df):
    """
    Valida a coluna 'Valor'.

    Regras:
    - Não pode ser NaN.
    - Não pode estar vazio.
    - Deve ser um valor numérico.
    - Valores negativos são convertidos para positivos.
    - Valores com mais de duas casas decimais são arredondados.

    Retorna:
        list: Lista de tuplas (linha, valor) contendo os valores inválidos.
    """

    valores_invalidos = []

    for indice, valor in enumerate(planilha_df["Valor"]):

        if pd.isna(valor):
            valores_invalidos.append((indice + 1, valor))
            continue

        # Trata valores digitados como texto.
        if isinstance(valor, str):
            valor = valor.strip().replace(",", ".")

        if valor == "":
            valores_invalidos.append((indice + 1, valor))
            continue

        # Tenta converter o valor para número.
        try:
            valor = float(valor)

        except (ValueError, TypeError):
            valores_invalidos.append((indice + 1, valor))
            continue

        # Remove o sinal negativo, mantendo apenas o valor absoluto.
        if valor < 0:
            valor = abs(valor)

        # Padroniza todos os valores para duas casas decimais.
        valor = round(valor, 2)

        planilha_df.loc[indice, "Valor"] = valor

    return valores_invalidos