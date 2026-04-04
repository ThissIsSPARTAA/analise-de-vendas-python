import pandas as pd
import matplotlib.pyplot as plt

# Ler dados
df = pd.read_csv('../dados/vendas.csv')

print("Dados:")
print(df)

# Criar faturamento
df['faturamento'] = df['quantidade'] * df['preco']

# Faturamento total
print("\nFaturamento total:", df['faturamento'].sum())

# Faturamento por produto
faturamento_produto = df.groupby('produto')['faturamento'].sum()
print("\nFaturamento por produto:")
print(faturamento_produto)

# Faturamento por categoria
faturamento_categoria = df.groupby('categoria')['faturamento'].sum()
print("\nFaturamento por categoria:")
print(faturamento_categoria)

# Produto mais vendido
mais_vendido = df.groupby('produto')['quantidade'].sum().idxmax()
print("\nProduto mais vendido:", mais_vendido)

# Top 3 produtos
top3 = faturamento_produto.sort_values(ascending=False).head(3)
print("\nTop 3 produtos mais lucrativos:")
print(top3)

# Gráfico
faturamento_produto.sort_values().plot(kind='barh')
plt.title('Faturamento por Produto')
plt.xlabel('Faturamento')
plt.ylabel('Produto')
plt.show()
