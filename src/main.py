from entrada import carregar_arquivo
from pipeline import validar_planilha
from analise import preparar_dados
from relatorio import gerar_relatorio

import sys


caminho_arquivo = input("Digite o caminho do arquivo: ")
planilha_df = carregar_arquivo(caminho_arquivo)

while planilha_df is None:
    caminho_arquivo = input("Digite o caminho do arquivo: ")
    planilha_df = carregar_arquivo(caminho_arquivo)

if not validar_planilha(planilha_df):
    sys.exit()    

preparar_dados(planilha_df)

gerar_relatorio(planilha_df)