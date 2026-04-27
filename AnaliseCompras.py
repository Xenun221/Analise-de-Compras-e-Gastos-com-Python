import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


try:
    df_lido = pd.read_excel('Banco de dados.xlsx', sheet_name='Vendas')

except FileNotFoundError:
    print("Erro: O arquivo 'Banco de dados.xlsx' não foi encontrado.")
   
# 1-Analise de quantidade de produtos
Quantidade_produto = df_lido.groupby(["NOME_CORRIGIDO"])["QUANT"].sum()

# 2-Analise TOP 5 produtos mais gastos 
top_produtos_5 = Quantidade_produto.sort_values(ascending=False).head(5)
print(top_produtos_5)

# 3-Analise fornecedores que mais gastamos
Notas_por_fornecedor = df_lido.groupby(["FORNECEDOR"])["Documento"].count()

# 4-Analise de fornecedores mais frequentes e com mais gastos
Total_por_fornecedor = df_lido.groupby(["FORNECEDOR"])["PRECO_TOTAL"].sum()
Notas_e_Total_por_fornecedor = pd.merge(Notas_por_fornecedor,Total_por_fornecedor, on='FORNECEDOR')
print(Notas_e_Total_por_fornecedor.sort_values(by='PRECO_TOTAL',ascending=False))
print("\n")

# 5-Graicos de pizza das lojas
Preco_Total_Lojas = df_lido.groupby(["LOJA"])["PRECO_TOTAL"].sum()

labels = Preco_Total_Lojas.index
sizes = Preco_Total_Lojas.values
colors = sns.color_palette('deep')[0:len(labels)]

explodir = [0, 0, 0.20, 0, 0, 0, 0, 0, 0]
plt.figure(figsize=(8, 8)) # Define o tamanho da figura.
plt.pie(
    sizes,
    labels=labels,
    explode=explodir,
    colors=colors,
    autopct='%1.1f%%',
    shadow=False,
    startangle=90
)

plt.title('Compras por Loja', fontsize=20, fontweight='bold')
plt.axis('equal')
plt.show()

# 6-Grafico de Barras por categoria
Compras_por_categoria = df_lido.groupby(["CATEGORIA"])["PRECO_TOTAL"].sum().reset_index()

plt.figure(figsize=(6, 4))

sns.barplot(
    data=Compras_por_categoria,
    x='CATEGORIA', 
    y='PRECO_TOTAL' 
)

plt.title('ANÁLISE POR CATEGORIA', fontsize=16, fontweight='bold')
plt.xlabel('CATEGORIA', fontsize=12)
plt.ylabel('TOTAL GASTOS', fontsize=12)
plt.show()

plt.figure(figsize=(10, 5))


vendas_mensais = df_lido.groupby('MES')['PRECO_TOTAL'].sum().reset_index()

sns.lineplot(
    data=vendas_mensais, 
    x='MES', 
    y='PRECO_TOTAL', 
    marker='o',       # Adiciona as bolinhas nos meses
    linewidth=2.5,    # Deixa a linha um pouco mais grossa
    color='teal'      # Uma cor estilosa
)

# Perfumaria (Títulos e Grades)
plt.title('EVOLUÇÃO DE GASTOS POR MÊS', fontsize=16, fontweight='bold')
plt.xlabel('Mês de Referência', fontsize=12)
plt.ylabel('Total Gasto (R$)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6) # Adiciona uma grade leve no fundo
plt.xticks(rotation=45) # Inclina os meses pra não embolar um no outro

plt.tight_layout()
plt.show()