"""
Análise de Dados de Vendas com Pandas
--------------------------------------
Script para apresentação: carrega os dados, explora, limpa, analisa e
gera gráficos com as principais conclusões.
"""
import pandas as pd
import matplotlib.pyplot as plt

pd.set_option("display.width", 120)

# =========================================================
# 1. CARGA DOS DADOS
# =========================================================
df = pd.read_csv("vendas_loja.csv", parse_dates=["data"])

print("=" * 60)
print("1. VISÃO GERAL DO DATASET")
print("=" * 60)
print(f"Formato (linhas, colunas): {df.shape}")
print("\nPrimeiras linhas:")
print(df.head())
print("\nTipos de dados:")
print(df.dtypes)

# =========================================================
# 2. QUALIDADE DOS DADOS (valores ausentes)
# =========================================================
print("\n" + "=" * 60)
print("2. VALORES AUSENTES")
print("=" * 60)
print(df.isnull().sum())

# Tratamento: preenche preço ausente com a média do produto e recalcula o total
df["preco_unitario"] = df.groupby("produto")["preco_unitario"].transform(
    lambda x: x.fillna(x.mean())
)
df["total_venda"] = (df["quantidade"] * df["preco_unitario"]).round(2)
print("\nValores ausentes após o tratamento:")
print(df.isnull().sum())

# =========================================================
# 3. ESTATÍSTICAS DESCRITIVAS
# =========================================================
print("\n" + "=" * 60)
print("3. ESTATÍSTICAS DESCRITIVAS")
print("=" * 60)
print(df[["quantidade", "preco_unitario", "total_venda"]].describe().round(2))

# =========================================================
# 4. FATURAMENTO POR CATEGORIA E PRODUTO
# =========================================================
print("\n" + "=" * 60)
print("4. FATURAMENTO POR CATEGORIA")
print("=" * 60)
faturamento_categoria = (
    df.groupby("categoria")["total_venda"].sum().sort_values(ascending=False)
)
print(faturamento_categoria.round(2))

print("\nTop 5 produtos por faturamento:")
faturamento_produto = (
    df.groupby("produto")["total_venda"].sum().sort_values(ascending=False)
)
print(faturamento_produto.head().round(2))

# =========================================================
# 5. FATURAMENTO POR REGIÃO
# =========================================================
print("\n" + "=" * 60)
print("5. FATURAMENTO POR REGIÃO")
print("=" * 60)
faturamento_regiao = (
    df.groupby("regiao")["total_venda"].sum().sort_values(ascending=False)
)
print(faturamento_regiao.round(2))

# =========================================================
# 6. EVOLUÇÃO MENSAL DO FATURAMENTO
# =========================================================
print("\n" + "=" * 60)
print("6. EVOLUÇÃO MENSAL DO FATURAMENTO")
print("=" * 60)
df["mes"] = df["data"].dt.to_period("M")
faturamento_mensal = df.groupby("mes")["total_venda"].sum()
print(faturamento_mensal.round(2))

# =========================================================
# 7. TICKET MÉDIO POR VENDA
# =========================================================
ticket_medio = df["total_venda"].mean()
print("\n" + "=" * 60)
print("7. TICKET MÉDIO")
print("=" * 60)
print(f"Ticket médio por venda: R$ {ticket_medio:.2f}")

# =========================================================
# 8. GRÁFICOS
# =========================================================
plt.style.use("seaborn-v0_8-whitegrid")

# 8.1 Faturamento por categoria (barras)
fig, ax = plt.subplots(figsize=(8, 5))
faturamento_categoria.plot(kind="bar", ax=ax, color="#4C72B0")
ax.set_title("Faturamento total por categoria")
ax.set_xlabel("Categoria")
ax.set_ylabel("Faturamento (R$)")
plt.tight_layout()
plt.savefig("grafico_faturamento_categoria.png", dpi=150)
plt.close()

# 8.2 Evolução mensal (linha)
fig, ax = plt.subplots(figsize=(9, 5))
faturamento_mensal.plot(kind="line", marker="o", ax=ax, color="#DD8452")
ax.set_title("Evolução mensal do faturamento")
ax.set_xlabel("Mês")
ax.set_ylabel("Faturamento (R$)")
plt.tight_layout()
plt.savefig("grafico_evolucao_mensal.png", dpi=150)
plt.close()

# 8.3 Faturamento por região (pizza)
fig, ax = plt.subplots(figsize=(6, 6))
faturamento_regiao.plot(kind="pie", ax=ax, autopct="%1.1f%%", startangle=90)
ax.set_title("Participação das regiões no faturamento")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("grafico_faturamento_regiao.png", dpi=150)
plt.close()

# 8.4 Top 5 produtos (barras horizontais)
fig, ax = plt.subplots(figsize=(8, 5))
faturamento_produto.head().sort_values().plot(kind="barh", ax=ax, color="#55A868")
ax.set_title("Top 5 produtos por faturamento")
ax.set_xlabel("Faturamento (R$)")
plt.tight_layout()
plt.savefig("grafico_top_produtos.png", dpi=150)
plt.close()

print("\nGráficos salvos: grafico_faturamento_categoria.png, "
      "grafico_evolucao_mensal.png, grafico_faturamento_regiao.png, "
      "grafico_top_produtos.png")

# =========================================================
# 9. CONCLUSÕES
# =========================================================
print("\n" + "=" * 60)
print("9. PRINCIPAIS CONCLUSÕES")
print("=" * 60)
categoria_top = faturamento_categoria.idxmax()
regiao_top = faturamento_regiao.idxmax()
produto_top = faturamento_produto.idxmax()
mes_top = faturamento_mensal.idxmax()
print(f"- Categoria com maior faturamento: {categoria_top}")
print(f"- Região com maior faturamento: {regiao_top}")
print(f"- Produto mais rentável: {produto_top}")
print(f"- Mês com maior faturamento: {mes_top}")
print(f"- Ticket médio: R$ {ticket_medio:.2f}")
