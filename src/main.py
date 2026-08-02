from entrada import carregar_arquivo
from validacao import validar_colunas_obrigatorias, normalizar_colunas, validar_colunas_duplicadas, validar_data
import sys

caminho_arquivo = input("Digite o caminho do arquivo:")
planilha_df = carregar_arquivo(caminho_arquivo)


while planilha_df is None:
    caminho_arquivo = input("Digite o caminho do arquivo:")
    planilha_df = carregar_arquivo(caminho_arquivo) 


normalizar_colunas(planilha_df)

faltantes = validar_colunas_obrigatorias(planilha_df)

if faltantes:
    print("A planilha está incompleta\n" "As seguintes colunas estão ausentes:\n")

    for coluna in faltantes:
        print(f"- {coluna}")
    sys.exit()  

duplicadas = validar_colunas_duplicadas(planilha_df)
if duplicadas:
    print("A planilha possui as seguintes colunas duplicadas:\n")    

    for coluna_duplicada in duplicadas:
        print(f" - {coluna_duplicada}")
    sys.exit()

datas_invalidas = validar_data(planilha_df)
if datas_invalidas:
    print("A planilha possui as seguintes datas inválidas:\n")    
    
    for indice, valor in (datas_invalidas):
        print(f" Linha: {indice} - {valor}")
    sys.exit()            