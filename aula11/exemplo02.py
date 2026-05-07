import pandas as pd

#importando dados csv
df_dados =pd.read_csv('./aula11/base1.csv', sep=';')
print(df_dados)
print()
print(df_dados.head(50))
print('\nMaior preço: ')
print(df_dados['preco'].max())
print('\nMenorr preço: ')
print(df_dados['preco'].min())
print('\nMédia de preço: ')
print(round(df_dados['preco'].mean()))
print('\ntotal de preço: ')
print(df_dados['preco'].sum())
