import pandas as pd
from google.colab import files
import chardet

# Upload do arquivo
uploaded = files.upload()

# Detectar o encoding do arquivo CSV
arquivo = 'remedios.csv'
with open(arquivo, 'rb') as f:
    encoding = chardet.detect(f.read())['encoding']

# Carregar o DataFrame usando o encoding detectado
df = pd.read_csv(arquivo, encoding=encoding)

# Loop principal do programa
while True:
    coluna_desejada = input("Digite o nome da coluna que deseja procurar (ou digite 'sair' para encerrar o programa): ")

    if coluna_desejada.lower() == 'sair':
        print("Encerrando o programa...")
        break

    if coluna_desejada in df.columns:
        valor_procurado = input(f"Digite o valor que deseja procurar na coluna '{coluna_desejada}': ")
        resultado = df.loc[df[coluna_desejada] == valor_procurado]
        display(resultado)
    else:
        print(f'A coluna desejada não se encontra no dataframe. Verifique se há algum erro de ortografia')

    # Perguntar ao usuário se deseja fazer mais alguma coisa ou sair
    continuar = input("Deseja fazer mais alguma coisa? (Digite 'sim' ou 'sair'): ")
    if continuar.lower() == 'sair':
        print("Encerrando o programa...")
        break
    elif continuar.lower() != 'sim':
        print("Opção inválida. Encerrando o programa...")
        break