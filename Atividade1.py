import numpy as np
import pandas as pd
import os


def formatar_real(valor):
    return f"R$ {valor:,.2f}".replace(".", "X").replace(",", ".").replace("X",",")


os.system('cls')
df_planilha_moveis = pd.read_csv('./aula03/planilha_moveis.csv')
print(df_planilha_moveis)

df_planilha_moveis['Total das vendas'] = (
    df_planilha_moveis['Vendidos'] * df_planilha_moveis['Preco']
).round(2)

# print(df_planilha_moveis['Total de vendas'])

total_vendas = df_planilha_moveis['Total das vendas'].sum()
maior_venda = df_planilha_moveis['Total das vendas'].max()
menor_venda = df_planilha_moveis['Total das vendas'].min()
media_vendas = df_planilha_moveis['Total das vendas'].mean()
mediana_vendas = df_planilha_moveis['Total das vendas'].median()

print(59*"=")
print('\nResumo: (R$)')
print(f'Total das Vendas:   {formatar_real(total_vendas)}')
print(f'Maior Venda:        {formatar_real(maior_venda)}')
print(f'Menor Venda:        {formatar_real(menor_venda)}')
print(f'Média das Vendas:   {formatar_real(media_vendas)}')
print(f'Mediana das Vendas: {formatar_real(mediana_vendas)}')