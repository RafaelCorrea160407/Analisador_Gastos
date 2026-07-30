from entrada import carregar_arquivo

caminho_arquivo = input("Digite o caminho do arquivo:")
planilha_df = carregar_arquivo(caminho_arquivo)


while planilha_df is None:
    caminho_arquivo = input("Digite o caminho do arquivo:")
    planilha_df = carregar_arquivo(caminho_arquivo)    
