from pathlib import Path
import pandas as pd

def carregar_arquivo(caminho_arquivo):
    caminho_arquivo = Path(caminho_arquivo)
    extensao = caminho_arquivo.suffix
    if not caminho_arquivo.is_file():
        print("Arquivo não encontrado.\n Verifique se o caminho está correto e tente novamente.")
        return
    if not extensao == ".xlsx":
        print("Formato de arquivo inválido.\n Apenas arquivos .xlsx são aceitos.")
        return
    try:
        planilha_df = pd.read_excel(caminho_arquivo)
        return planilha_df

    except PermissionError:
        print("Erro: sem permissão para acessar este arquivo.")
        return

    except ValueError:
        print("Erro: formato de arquivo inválido.")
        return 

    except OSError as erro:
        print(f"Erro de sistema operacional: {erro}")
        return 