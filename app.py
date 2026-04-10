import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("Dashboard de Vendas Online")

# 1. Carregar os dados
# Para simular o carregamento do seu ambiente Colab, vamos carregar o CSV novamente
df = pd.read_csv('/content/online_retail.csv')

# 2. Criar a coluna 'Total_Vendas'
df['Total_Vendas'] = df['Quantity'] * df['UnitPrice']

# 3. Calcular as vendas por país
sales_by_country = df.groupby('Country')['Total_Vendas'].sum().sort_values(ascending=False).reset_index()

# --- Layout do Dashboard ---
st.header("Vendas Totais por País")

# Criar gráfico de barras interativo com Plotly Express
fig = px.bar(
sales_by_country.head(20), # Mostra os 20 principais países para melhor visualização
x='Country',
y='Total_Vendas',
title='Total de Vendas por País (Top 20)',
labels={'Country': 'País', 'Total_Vendas': 'Total de Vendas'}
)

fig.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig, use_container_width=True)

st.header("Receita Geral")
st.metric(label="Receita Total", value=f"R$ {df['Total_Vendas'].sum():,.2f}")

st.write("### Dados Detalhados (Top 10 Países)")
st.dataframe(sales_by_country.head(10))
