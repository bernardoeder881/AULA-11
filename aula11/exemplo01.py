#pip install pandas no terminal
#p/ desinstalar : pip uninstall pandas
import pandas as pd

dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salários':[2500, 1800, 7500,]
}
#'pyton'.capitalize()
print(dados)
print(type(dados))


#Usando p pandas

df_dados = pd.DataFrame(dados)
print(df_dados)
print('\nPrintando os cargos\n')
print(df_dados['cargos'])
print('\nPrintando os salários\n')
print(df_dados['salários'])

