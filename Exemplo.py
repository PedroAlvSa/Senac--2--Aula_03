import numpy as np
import pandas as pd
import os

os.system('cls')
df_planilha_custos = pd.read_csv('./aula03/planilha_de_custos.csv')
# print(df_planilha_custos)
print((df_planilha_custos).head())

df_planilha_custos['Custo Total (R$)'] = (
    df_planilha_custos['Preco de Compra (R$)'] +
    (df_planilha_custos['Preco de Compra (R$)'] * df_planilha_custos['Imposto (%)']) / 100 +
    df_planilha_custos['Frete (R$)'] +
    df_planilha_custos['Taxa Operacional (R$)']
).round(2)

# print(df_planilha_custos).head()
print(df_planilha_custos[['Produto', 'Custo Total (R$)']].head())

Total_custos = df_planilha_custos['Custo Total (R$)'].sum()
media_custos = df_planilha_custos['Custo Total (R$)'].mean()
menor_custo = df_planilha_custos['Custo Total (R$)'].min()
maior_custo = df_planilha_custos['Custo Total (R$)'].max()

print(40*"=")
print('\nResumo: (R$)')
print(f'Total: {Total_custos}')
print(f'Média de Custo: {media_custos}')
print(f'Menor Custo: {menor_custo}')
print(f'Maior Custo: {maior_custo}')

# -------------------------------- Medidas Estatísticas - Biblioteca Numpy --------------------------------------

array_custo_total = np.array(df_planilha_custos['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

# Calculando os Quartis
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\nMedidas Estatísticas')
print(30*"=")
print(f'Media: {media}')
print(f'Mediana: {mediana}')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')