from entrada import carregar_arquivo
from validacao import validar_colunas_obrigatorias, normalizar_colunas

caminho_arquivo = input("Digite o caminho do arquivo:")
planilha_df = carregar_arquivo(caminho_arquivo)


while planilha_df is None:
    caminho_arquivo = input("Digite o caminho do arquivo:")
    planilha_df = carregar_arquivo(caminho_arquivo) 


colunas_normalizadas = normalizar_colunas(planilha_df)

faltantes = validar_colunas_obrigatorias(planilha_df)
if not faltantes:
    print("Planilha validada com sucesso")
else:
    print("A planilha está incompleta\n" "As seguintes colunas estão ausentes:\n")
    for coluna in faltantes:
        print(f"- {coluna}")    