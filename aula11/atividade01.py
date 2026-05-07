import pandas as pd

dados = {
    'Nome':['Thor','Hulk','Spider'],
    'Lançamento':['Janeiro 27','Fevereiro 28','Março 29'],
    'Gênero':['Mitologia','Ação', 'Aventura']
}

df_dados = pd.DataFrame(dados)
print(df_dados.to_string(justify='left'))


