from pathlib import Path
import pandas as pd


def carregar_arquivo(caminho_arquivo):
    caminho_arquivo = Path(caminho_arquivo)
    extensao = caminho_arquivo.suffix.lower()

    if not caminho_arquivo.is_file():
        print("Arquivo não encontrado.\nVerifique se o caminho está correto e tente novamente.")
        return

    if extensao not in [".xlsx", ".xls", ".csv"]:
        print("Formato de arquivo inválido.\nApenas arquivos .xlsx, .xls e .csv são aceitos.")
        return

    try:
        if extensao == ".csv":
            planilha_df = pd.read_csv(caminho_arquivo, sep=None, engine="python")
        else:
            planilha_df = pd.read_excel(caminho_arquivo)

        return planilha_df

    except PermissionError:
        print("Erro: sem permissão para acessar este arquivo.")
        return

    except ValueError:
        print("Erro: formato de arquivo inválido ou arquivo corrompido.")
        return

    except OSError as erro:
        print(f"Erro de sistema operacional: {erro}")
        return