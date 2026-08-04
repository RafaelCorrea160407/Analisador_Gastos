from entrada import carregar_arquivo
from pipeline import validar_planilha
from analise import preparar_dados
from relatorio import gerar_relatorios

import sys


# ============================================================
#                   CARREGAMENTO DA PLANILHA
# ============================================================

caminho_arquivo = input("Digite o caminho da planilha: ")

planilha_df = carregar_arquivo(caminho_arquivo)

while planilha_df is None:
    caminho_arquivo = input("Digite o caminho da planilha: ")
    planilha_df = carregar_arquivo(caminho_arquivo)


# ============================================================
#                    VALIDAÇÃO DA PLANILHA
# ============================================================

if not validar_planilha(planilha_df):
    sys.exit()


# ============================================================
#                  PREPARAÇÃO DOS DADOS
# ============================================================

preparar_dados(planilha_df)


# ============================================================
#               GERAÇÃO DOS RELATÓRIOS
# ============================================================

gerar_relatorios(planilha_df)